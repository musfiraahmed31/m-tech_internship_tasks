import os
import time
import pandas as pd
import numpy as np
import joblib
import json
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

class MLPipeline:
    def __init__(self, models_dir="models"):
        self.models_dir = models_dir
        if not os.path.exists(self.models_dir):
            os.makedirs(self.models_dir)
            
        self.model = None
        self.scaler = None
        self.encoders = {}
        self.feature_metadata = {}
        
    def log(self, message, log_callback=None):
        if log_callback:
            log_callback(message)
        print(message)
        
    def validate_data(self, df, target_col):
        if df.empty:
            raise ValueError("Dataset is empty.")
        if target_col not in df.columns:
            raise ValueError(f"Target column '{target_col}' not found in dataset.")

    def clean_data(self, df):
        # Remove duplicate rows
        df = df.drop_duplicates()
        # Drop rows with too many missing values (heuristic)
        df = df.dropna(thresh=len(df.columns) - 2)
        # For remaining missing values, we'll impute during feature processing
        return df

    def train_model(self, dataset_path, target_col, algo, scale_features_flag, split_ratio, random_state, shuffle, log_callback=None):
        try:
            self.log("Loading dataset...", log_callback)
            if not os.path.exists(dataset_path):
                raise FileNotFoundError(f"Dataset not found at: {dataset_path}")
            
            df = pd.read_csv(dataset_path)
            
            # Step 1 Validation
            self.validate_data(df, target_col)
            
            # Step 2 Data Cleaning
            self.log("Cleaning data...", log_callback)
            df = self.clean_data(df)
            
            # Identify feature columns
            feature_cols = [col for col in df.columns if col != target_col]
            X = df[feature_cols].copy()
            y = df[target_col].copy()
            
            # Identify numeric vs categorical
            numeric_cols = X.select_dtypes(include=['int64', 'float64']).columns.tolist()
            categorical_cols = X.select_dtypes(include=['object', 'category', 'bool']).columns.tolist()
            
            # Impute missing values
            self.log("Imputing missing values...", log_callback)
            for col in numeric_cols:
                X[col] = X[col].fillna(X[col].median())
            for col in categorical_cols:
                X[col] = X[col].fillna(X[col].mode()[0] if not X[col].mode().empty else "Unknown")
            
            # Step 3 Encoding Categorical Variables
            self.log("Encoding categorical variables...", log_callback)
            self.encoders = {}
            for col in categorical_cols:
                X[col] = X[col].astype(str).str.strip()
                encoder = LabelEncoder()
                X[col] = encoder.fit_transform(X[col])
                self.encoders[col] = encoder
                
            # Step 4 Feature Scaling
            self.log("Scaling features...", log_callback)
            if scale_features_flag:
                self.scaler = StandardScaler()
                X_processed = self.scaler.fit_transform(X)
            else:
                self.scaler = None
                X_processed = X.values
                
            # Save Feature Metadata for Prediction UI
            self.feature_metadata = {
                "features": feature_cols,
                "numeric_cols": numeric_cols,
                "categorical_cols": categorical_cols,
                "categorical_classes": {col: self.encoders[col].classes_.tolist() for col in categorical_cols}
            }
                
            # Step 5 Train/Test Split
            self.log(f"Splitting data (Train: {split_ratio}%, Test: {100-split_ratio}%)...", log_callback)
            test_size = 1.0 - (split_ratio / 100.0)
            X_train, X_test, y_train, y_test = train_test_split(
                X_processed, y, test_size=test_size, random_state=random_state, shuffle=shuffle
            )
            
            # Step 6 Train Model
            self.log(f"Training {algo}...", log_callback)
            start_time = time.time()
            if algo == "Linear Regression":
                self.model = LinearRegression()
            else:
                self.model = LinearRegression() # Default fallback
                
            self.model.fit(X_train, y_train)
            training_time = time.time() - start_time
            
            # Step 7 Model Evaluation
            self.log("Evaluating model...", log_callback)
            y_pred = self.model.predict(X_test)
            
            mae = mean_absolute_error(y_test, y_pred)
            mse = mean_squared_error(y_test, y_pred)
            rmse = np.sqrt(mse)
            r2 = r2_score(y_test, y_pred)
            
            metrics = {
                "MAE": mae,
                "MSE": mse,
                "RMSE": rmse,
                "R2": r2,
                "Training Time": training_time
            }
            
            # Step 8 Save Model & Encoders
            self.log("Saving model...", log_callback)
            joblib.dump(self.model, os.path.join(self.models_dir, "house_model.pkl"))
            if self.scaler:
                joblib.dump(self.scaler, os.path.join(self.models_dir, "scaler.pkl"))
            else:
                # Remove old scaler if it exists
                scaler_path = os.path.join(self.models_dir, "scaler.pkl")
                if os.path.exists(scaler_path): os.remove(scaler_path)
                
            joblib.dump(self.encoders, os.path.join(self.models_dir, "encoders.pkl"))
            
            with open(os.path.join(self.models_dir, "feature_metadata.json"), "w") as f:
                json.dump(self.feature_metadata, f, indent=4)
            
            # Step 9 Logging & Completion
            self.log("Training completed successfully.", log_callback)
            return True, metrics
            
        except Exception as e:
            self.log(f"ERROR: {str(e)}", log_callback)
            import traceback
            traceback.print_exc()
            return False, str(e)
