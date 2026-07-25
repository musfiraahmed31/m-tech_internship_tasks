import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler
import joblib
import os

class DataPreprocessor:
    def __init__(self):
        self.label_encoders = {}
        self.scaler = StandardScaler()
        self.categorical_cols = ['gender', 'Partner', 'Dependents', 'InternetService', 'Contract']
        self.numerical_cols = ['tenure', 'MonthlyCharges', 'TotalCharges']
        
    def fit_transform(self, df):
        """Fits encoders/scalers and transforms the training data."""
        processed_df = df.copy()
        
        # Handle TotalCharges if it's imported as string (common issue in Telco dataset)
        if processed_df['TotalCharges'].dtype == 'object':
            processed_df['TotalCharges'] = pd.to_numeric(processed_df['TotalCharges'], errors='coerce')
        
        processed_df['TotalCharges'] = processed_df['TotalCharges'].fillna(0)
        
        # Encode categorical variables
        for col in self.categorical_cols:
            le = LabelEncoder()
            processed_df[col] = le.fit_transform(processed_df[col].astype(str))
            self.label_encoders[col] = le
            
        # Scale numerical variables
        processed_df[self.numerical_cols] = self.scaler.fit_transform(processed_df[self.numerical_cols])
        
        # Encode target variable
        if 'Churn' in processed_df.columns:
            le_target = LabelEncoder()
            processed_df['Churn'] = le_target.fit_transform(processed_df['Churn'].astype(str))
            self.label_encoders['Churn'] = le_target
            
        return processed_df
    
    def transform(self, df):
        """Transforms new data using fitted encoders/scalers."""
        processed_df = df.copy()
        
        if 'TotalCharges' in processed_df.columns and processed_df['TotalCharges'].dtype == 'object':
            processed_df['TotalCharges'] = pd.to_numeric(processed_df['TotalCharges'], errors='coerce')
        
        if 'TotalCharges' in processed_df.columns:
            processed_df['TotalCharges'] = processed_df['TotalCharges'].fillna(0)
        
        for col in self.categorical_cols:
            if col in processed_df.columns:
                le = self.label_encoders[col]
                processed_df[col] = processed_df[col].astype(str)
                # Map unseen values to a default (0)
                classes = le.classes_
                processed_df[col] = processed_df[col].apply(lambda x: x if x in classes else classes[0])
                processed_df[col] = le.transform(processed_df[col])
                
        if all(col in processed_df.columns for col in self.numerical_cols):
            processed_df[self.numerical_cols] = self.scaler.transform(processed_df[self.numerical_cols])
            
        return processed_df

    def save(self, filepath='models/preprocessor.joblib'):
        """Saves the fitted preprocessor."""
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        joblib.dump(self, filepath)
        
    @staticmethod
    def load(filepath='models/preprocessor.joblib'):
        """Loads a saved preprocessor."""
        return joblib.load(filepath)

def load_and_split_data(filepath='data/churn_dataset.csv'):
    df = pd.read_csv(filepath)
    
    # Drop customer ID as it's not useful for prediction
    if 'customerID' in df.columns:
        df = df.drop('customerID', axis=1)
        
    preprocessor = DataPreprocessor()
    df_processed = preprocessor.fit_transform(df)
    
    X = df_processed.drop('Churn', axis=1)
    y = df_processed['Churn']
    
    from sklearn.model_selection import train_test_split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Save the fitted preprocessor for GUI use
    preprocessor.save(os.path.join(os.path.dirname(os.path.dirname(__file__)), 'models', 'preprocessor.joblib'))
    
    return X_train, X_test, y_train, y_test, preprocessor
