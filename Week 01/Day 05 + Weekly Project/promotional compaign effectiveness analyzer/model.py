import pandas as pd
import numpy as np
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, confusion_matrix
from sklearn.preprocessing import LabelEncoder, StandardScaler

def analyze_campaign_data(df: pd.DataFrame, target_col: str, feature_cols: list) -> dict:
    """
    Analyzes the campaign data using Scikit-learn.
    Returns a dictionary containing accuracy, precision, recall, confusion matrix, 
    feature importances, and pipeline objects for future predictions.
    """
    
    # 1. Select Columns
    df_filtered = df[feature_cols + [target_col]].copy()
    
    # Drop rows where the *Target* is missing (we can't train if we don't know the answer)
    df_filtered.dropna(subset=[target_col], inplace=True)

    if len(df_filtered) == 0:
        raise ValueError("Dataset is empty after dropping rows with missing target values.")

    X = df_filtered[feature_cols]
    y = df_filtered[target_col]

    # 2. Preprocess the target variable if it's not numeric
    class_names = []
    le = None
    if y.dtype == 'object' or y.dtype == 'bool':
        le = LabelEncoder()
        y = le.fit_transform(y)
        class_names = [str(cls) for cls in le.classes_]
    else:
        class_names = [str(cls) for cls in np.unique(y)]

    # 3. Preprocess features (One-Hot Encode categorical text variables)
    categorical_cols = X.select_dtypes(include=['object', 'category']).columns.tolist()
    
    if categorical_cols:
        X = pd.get_dummies(X, columns=categorical_cols, drop_first=True)
        
    # Ensure all remaining columns are numeric
    X = X.apply(pd.to_numeric, errors='coerce')
    
    # Advanced Cleaning: Impute missing values with column means
    if X.isnull().values.any():
        X.fillna(X.mean(), inplace=True)

    if X.empty:
        raise ValueError("No valid numeric or categorical features could be extracted.")

    # 4. Standard Scaling
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    X_final = pd.DataFrame(X_scaled, columns=X.columns)

    # 5. Train-Test Split
    X_train, X_test, y_train, y_test = train_test_split(X_final, y, test_size=0.2, random_state=42)

    # 6. Model Training
    model = RandomForestClassifier(
        n_estimators=100, 
        max_depth=10, 
        class_weight='balanced',
        random_state=42,
        n_jobs=-1
    )
    model.fit(X_train, y_train)
    
    # 7. Prediction and Evaluation
    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    
    precision = precision_score(y_test, predictions, average='weighted', zero_division=0)
    recall = recall_score(y_test, predictions, average='weighted', zero_division=0)
    cm = confusion_matrix(y_test, predictions)

    # 8. Extract Feature Importances
    importances = model.feature_importances_
    feature_names = X_final.columns.tolist()
    
    importance_data = sorted(zip(feature_names, importances), key=lambda x: x[1], reverse=True)
    
    # 9. Format Text Output
    output = "--- Executive Analysis Report ---\n\n"
    output += f"Overall System Accuracy: {accuracy * 100:.1f}%\n"
    output += f"Prediction Precision:    {precision * 100:.1f}%\n\n"
    
    output += "Top 5 Marketing Drivers (Relative Impact):\n"
    
    top_5 = importance_data[:5]
    for name, imp in top_5:
        clean_name = name.replace('_', ' ').title()
        output += f" ✓ {clean_name:<25} {imp * 100:>5.1f}%\n"

    # Dynamic Interpretation
    if top_5:
        top_feature = top_5[0][0].replace('_', ' ').title()
        top_impact = top_5[0][1] * 100
        output += f"\nBUSINESS INSIGHT:\nThe single most critical factor driving your sales is '{top_feature}' ({top_impact:.1f}% impact). Focusing your marketing budget on optimizing '{top_feature}' will yield the highest return on investment."
    else:
        output += "\nBUSINESS INSIGHT:\nNot enough data to form a business interpretation."
    
    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "confusion_matrix": cm,
        "class_names": class_names,
        "importance_data": importance_data,
        "report_text": output,
        "model": model,
        "scaler": scaler,
        "train_columns": feature_names,
        "label_encoder": le
    }

def predict_new_data(new_df: pd.DataFrame, feature_cols: list, model, scaler, train_columns: list, label_encoder) -> pd.DataFrame:
    """
    Applies the trained ML pipeline to completely unseen data to generate predictions.
    """
    # 1. Select features
    if not all(col in new_df.columns for col in feature_cols):
        missing = [col for col in feature_cols if col not in new_df.columns]
        raise ValueError(f"New dataset is missing required features: {missing}")

    X_new = new_df[feature_cols].copy()
    
    # 2. Preprocess (One-Hot Encode)
    categorical_cols = X_new.select_dtypes(include=['object', 'category']).columns.tolist()
    if categorical_cols:
        X_new = pd.get_dummies(X_new, columns=categorical_cols, drop_first=True)
        
    X_new = X_new.apply(pd.to_numeric, errors='coerce')
    if X_new.isnull().values.any():
        X_new.fillna(X_new.mean(), inplace=True)
        X_new.fillna(0, inplace=True) # Fallback if mean is NaN

    # 3. Align columns to match the training data exactly
    # Add missing dummy columns with 0
    for col in train_columns:
        if col not in X_new.columns:
            X_new[col] = 0
            
    # Drop extra dummy columns that weren't in training
    X_new = X_new[train_columns]
    
    # 4. Scale
    X_scaled = scaler.transform(X_new)
    
    # 5. Predict
    predictions = model.predict(X_scaled)
    
    # 6. Decode labels if necessary
    if label_encoder is not None:
        predictions = label_encoder.inverse_transform(predictions)
        
    # 7. Create a copy of the original df and add predictions
    result_df = new_df.copy()
    result_df['Model_Prediction'] = predictions
    
    return result_df

def save_pipeline(pipeline_dict: dict, filepath: str = 'saved_model.pkl'):
    """Saves the trained model pipeline to disk."""
    joblib.dump(pipeline_dict, filepath)

def load_pipeline(filepath: str = 'saved_model.pkl') -> dict:
    """Loads a saved model pipeline from disk."""
    return joblib.load(filepath)
