import os
import joblib
import time
import json
import numpy as np
import pandas as pd

class PredictionService:
    def __init__(self, models_dir="models"):
        self.models_dir = models_dir
        self.model = None
        self.scaler = None
        self.encoders = {}
        self.feature_metadata = {}
        self.loaded = False
        
    def load_models(self):
        required_files = [
            "house_model.pkl",
            "feature_metadata.json"
        ]
        
        for file in required_files:
            if not os.path.exists(os.path.join(self.models_dir, file)):
                self.loaded = False
                return False, f"Missing required file: {file}"
                
        try:
            self.model = joblib.load(os.path.join(self.models_dir, "house_model.pkl"))
            
            if os.path.exists(os.path.join(self.models_dir, "scaler.pkl")):
                self.scaler = joblib.load(os.path.join(self.models_dir, "scaler.pkl"))
            else:
                self.scaler = None
                
            if os.path.exists(os.path.join(self.models_dir, "encoders.pkl")):
                self.encoders = joblib.load(os.path.join(self.models_dir, "encoders.pkl"))
            else:
                self.encoders = {}
                
            with open(os.path.join(self.models_dir, "feature_metadata.json"), "r") as f:
                self.feature_metadata = json.load(f)
                
            self.loaded = True
            return True, "Models loaded successfully."
        except Exception as e:
            self.loaded = False
            import traceback
            traceback.print_exc()
            return False, f"Error loading models: {str(e)}"
            
    def predict(self, features_dict):
        """
        features_dict: A dictionary mapping feature names to their raw values from the UI.
        """
        if not self.loaded:
            return False, "Model not loaded.", None
            
        start_time = time.time()
        try:
            # 1. Prepare data in the correct order based on feature_metadata
            ordered_features = self.feature_metadata["features"]
            numeric_cols = self.feature_metadata["numeric_cols"]
            categorical_cols = self.feature_metadata["categorical_cols"]
            
            # Create a dataframe from the single row of input
            df = pd.DataFrame([features_dict])
            
            # Ensure correct types and encoding
            for col in numeric_cols:
                df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
                
            for col in categorical_cols:
                if col in self.encoders:
                    # Handle unknown classes by mapping to a safe fallback or throwing error
                    val = str(df[col].iloc[0]).strip()
                    try:
                        encoded_val = self.encoders[col].transform([val])[0]
                    except ValueError:
                        # Fallback if unrecognised class is entered
                        encoded_val = 0 
                    df[col] = encoded_val
                    
            # Extract the numpy array in the precise order used during training
            feature_vector = df[ordered_features].values
            
            # 2. Scale
            if self.scaler:
                scaled_features = self.scaler.transform(feature_vector)
            else:
                scaled_features = feature_vector
                
            # 3. Predict
            prediction = self.model.predict(scaled_features)[0]
            
            pred_time = time.time() - start_time
            return True, round(prediction, 2), pred_time
            
        except Exception as e:
            import traceback
            traceback.print_exc()
            return False, str(e), None
