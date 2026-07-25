import os
import pandas as pd
from tkinter import filedialog
from models.ml_pipeline import MLPipeline
from models.prediction_service import PredictionService
from database.db_service import DBService
from ui.loading_manager import LoadingManager
from utils.notification_service import NotificationService
from utils.logging_service import LoggingService
from utils.error_handler import ErrorHandler

class RunPredictionController:
    def __init__(self, view, app_state):
        self.view = view
        self.app_state = app_state
        
        self.ml_pipeline = MLPipeline()
        self.pred_service = PredictionService()
        self.db_service = DBService()
        
        # Bind buttons
        self.view.load_btn.configure(command=self.load_dataset)
        self.view.train_btn.configure(command=self.train_model)
        self.view.predict_btn.configure(command=self.make_prediction)
        self.view.clear_btn.configure(command=self.clear_fields)
        
        # Initial model loading check
        self.check_model_status()
        
    def check_model_status(self, force_reload=False):
        if self.pred_service.loaded and not force_reload:
            self.view.predict_btn.configure(state="normal")
            self.view.reset_result(model_loaded=True)
            self.view.generate_form(self.pred_service.feature_metadata)
            return
            
        success, msg = self.pred_service.load_models()
        if not success:
            self.view.predict_btn.configure(state="disabled")
            self.view.reset_result(model_loaded=False)
            self.view.generate_form(None)
        else:
            self.view.predict_btn.configure(state="normal")
            self.view.reset_result(model_loaded=True)
            self.view.generate_form(self.pred_service.feature_metadata)
            
    def load_dataset(self):
        filepath = filedialog.askopenfilename(
            title="Select Dataset",
            filetypes=[("CSV Files", "*.csv"), ("All Files", "*.*")]
        )
        if not filepath:
            return
            
        try:
            df = pd.read_csv(filepath)
            self.app_state["dataset_path"] = filepath
            
            self.view.file_lbl.configure(text=f"{os.path.basename(filepath)} - {len(df)} rows")
            
            # Populate target dropdown
            cols = list(df.columns)
            self.view.target_cb.configure(values=cols)
            if cols:
                # Try to guess common target column names
                guess = cols[-1]
                for c in cols:
                    cl = c.lower()
                    if cl in ['price', 'churn', 'target', 'label', 'outcome']:
                        guess = c
                        break
                self.view.target_cb.set(guess)
                
            self.view.train_btn.configure(state="normal")
            NotificationService.show_success("Dataset Loaded", "Please select a target column and click Train Model.")
        except Exception as e:
            ErrorHandler.handle(e, "Failed to read dataset")
            
    def train_model(self):
        target_col = self.view.target_cb.get()
        filepath = self.app_state.get("dataset_path")
        
        if not filepath or not os.path.exists(filepath):
            NotificationService.show_error("Error", "Please load a valid dataset first.")
            return
            
        if not target_col:
            NotificationService.show_error("Error", "Please select a target column.")
            return
            
        self.app_state["target_col"] = target_col
        
        LoadingManager.get_instance().show("Training", f"Training model to predict '{target_col}'...")
        self.view.after(500, lambda: self._do_train(filepath, target_col))
        
    def _do_train(self, filepath, target_col):
        try:
            # Provide default arguments for the pipeline
            success, result = self.ml_pipeline.train_model(
                dataset_path=filepath,
                target_col=target_col,
                algo="Linear Regression",
                scale_features_flag=True,
                split_ratio=80,
                random_state=42,
                shuffle=True
            )
            
            if not success:
                NotificationService.show_error("Training Failed", result)
                return
                
            metrics = result
            self.app_state["model_updated"] = True
            
            self.check_model_status(force_reload=True)
            
            acc = metrics.get('R2', metrics.get('Accuracy', 0))
            NotificationService.show_success("Training Complete", f"Model trained successfully! Accuracy: {acc:.2%}")
        except Exception as e:
            ErrorHandler.handle(e, "Training Failed")
        finally:
            LoadingManager.get_instance().hide()
            
    def make_prediction(self):
        if not self.pred_service.loaded:
            NotificationService.show_error("Error", "Model is not trained.")
            return
            
        raw_features = self.view.get_input_values()
        
        errors = []
        for feature, val in raw_features.items():
            if str(val).strip() == "":
                errors.append(f"'{feature}' cannot be empty.")
        
        if errors:
            error_msg = "\n".join(errors)
            NotificationService.show_error("Validation Error", f"Please fix the following errors:\n\n{error_msg}")
            return
            
        LoadingManager.get_instance().show("Predicting", "Calculating prediction...")
        self.view.after(100, lambda: self._do_predict(raw_features))
        
    def _do_predict(self, raw_features):
        try:
            success, result, pred_time = self.pred_service.predict(raw_features)
            LoadingManager.get_instance().hide()
            
            if success:
                price_str = f"{result:,.2f}"
                self.view.update_result(price_str, "Successful")
                try:
                    self.db_service.save_prediction(raw_features, result)
                    LoggingService.info(f"Prediction saved: {price_str}")
                    NotificationService.show_success("Success", "Prediction generated and saved successfully!")
                except Exception as e:
                    NotificationService.show_warning("Database Error", f"Prediction successful, but failed to save history to DB:\n{e}")
            else:
                NotificationService.show_error("Prediction Error", f"An error occurred during prediction:\n\n{result}")
        except Exception as e:
            LoadingManager.get_instance().hide()
            ErrorHandler.handle(e, "Prediction Error")
            
    def clear_fields(self):
        self.view.clear_inputs()
        self.view.reset_result(model_loaded=self.pred_service.loaded)
