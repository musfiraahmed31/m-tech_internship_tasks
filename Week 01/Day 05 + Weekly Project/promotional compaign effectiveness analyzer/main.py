import customtkinter as ctk
from tkinter import filedialog, messagebox
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from sklearn.metrics import ConfusionMatrixDisplay
import os

from model import analyze_campaign_data, predict_new_data, save_pipeline, load_pipeline

# Set the overall appearance
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class CampaignAnalyzerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Promotional Campaign Effectiveness Analyzer (Premium)")
        self.geometry("1100x750")
        
        self.df = None
        self.feature_checkboxes = {}
        self.current_report_text = ""
        self.pipeline = None # Stores the trained model and scaler state

        self.setup_ui()
        self.check_for_saved_model() # Auto-load model if it exists

    def setup_ui(self):
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # --- Left Pane (Sidebar Controls) ---
        self.sidebar_frame = ctk.CTkFrame(self, width=320, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(9, weight=1)

        self.title_label = ctk.CTkLabel(self.sidebar_frame, text="Campaign\nAnalyzer", font=ctk.CTkFont(size=24, weight="bold"))
        self.title_label.grid(row=0, column=0, padx=20, pady=(20, 0))
        
        # Model Status Indicator (Hidden from user to reduce technical jargon)
        self.status_label = ctk.CTkLabel(self.sidebar_frame, text="", text_color="orange", font=ctk.CTkFont(size=12, slant="italic"))
        # self.status_label.grid(row=1, column=0, padx=20, pady=(0, 15)) # Hidden

        # 1. Load Data
        self.load_btn = ctk.CTkButton(self.sidebar_frame, text="1. Upload Data (CSV)", command=self.load_data)
        self.load_btn.grid(row=2, column=0, padx=20, pady=(10, 5))
        
        self.load_help = ctk.CTkLabel(self.sidebar_frame, text="Upload past data to teach the AI.", text_color="gray", font=ctk.CTkFont(size=11))
        self.load_help.grid(row=3, column=0, padx=20, pady=(0, 5))

        self.file_label = ctk.CTkLabel(self.sidebar_frame, text="No file loaded", text_color="#3498db", font=ctk.CTkFont(size=12))
        self.file_label.grid(row=4, column=0, padx=20, pady=(0, 10))

        # 2. Target Variable
        self.target_label = ctk.CTkLabel(self.sidebar_frame, text="2. What are we predicting?", anchor="w", font=ctk.CTkFont(weight="bold"))
        self.target_label.grid(row=5, column=0, padx=20, pady=(10, 0), sticky="w")
        
        self.target_var = ctk.StringVar(value="")
        self.target_dropdown = ctk.CTkComboBox(self.sidebar_frame, variable=self.target_var, values=[""], state="readonly")
        self.target_dropdown.grid(row=6, column=0, padx=20, pady=5, sticky="ew")

        # 3. Features
        self.features_label = ctk.CTkLabel(self.sidebar_frame, text="3. Select Marketing Tactics:", anchor="w", font=ctk.CTkFont(weight="bold"))
        self.features_label.grid(row=7, column=0, padx=20, pady=(15, 0), sticky="w")
        
        self.features_help = ctk.CTkLabel(self.sidebar_frame, text="(Check tactics to analyze)", text_color="gray", font=ctk.CTkFont(size=11), anchor="w")
        self.features_help.grid(row=8, column=0, padx=20, pady=(0, 5), sticky="w")
        
        self.features_scroll_frame = ctk.CTkScrollableFrame(self.sidebar_frame, label_text="Data Columns")
        self.features_scroll_frame.grid(row=9, column=0, padx=20, pady=5, sticky="nsew")

        # 4. Run Button
        self.run_btn = ctk.CTkButton(self.sidebar_frame, text="4. Run Campaign Analysis", fg_color="#2ecc71", hover_color="#27ae60", text_color="white", font=ctk.CTkFont(weight="bold"), command=self.run_analysis, state="disabled")
        self.run_btn.grid(row=10, column=0, padx=20, pady=10)

        # 5. Predict Button
        self.predict_btn = ctk.CTkButton(self.sidebar_frame, text="5. Apply Findings to New Data", fg_color="#9b59b6", hover_color="#8e44ad", text_color="white", font=ctk.CTkFont(weight="bold"), command=self.predict_data_workflow, state="disabled")
        self.predict_btn.grid(row=11, column=0, padx=20, pady=(0, 20))

        # --- Right Pane (Results Area) ---
        self.results_frame = ctk.CTkFrame(self)
        self.results_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        self.results_frame.grid_rowconfigure(1, weight=1)
        self.results_frame.grid_columnconfigure(0, weight=1)

        # Header for Results + Save Button
        self.header_frame = ctk.CTkFrame(self.results_frame, fg_color="transparent")
        self.header_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=(10,0))
        self.header_frame.grid_columnconfigure(0, weight=1)
        
        self.results_title = ctk.CTkLabel(self.header_frame, text="Analysis Results", font=ctk.CTkFont(size=20, weight="bold"))
        self.results_title.grid(row=0, column=0, sticky="w")
        
        self.save_btn = ctk.CTkButton(self.header_frame, text="Save Report", width=100, command=self.save_report, state="disabled")
        self.save_btn.grid(row=0, column=1, sticky="e")

        # Text Box for Report
        self.results_text = ctk.CTkTextbox(self.results_frame, height=150, font=ctk.CTkFont("Consolas", size=12))
        self.results_text.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

        # Frame for Visualizations
        self.chart_frame = ctk.CTkFrame(self.results_frame, height=350)
        self.chart_frame.grid(row=2, column=0, padx=10, pady=10, sticky="nsew")
        self.results_frame.grid_rowconfigure(2, weight=2)

    def check_for_saved_model(self):
        """Silently checks for a pre-trained model and loads it if available."""
        if os.path.exists('saved_model.pkl'):
            try:
                self.pipeline = load_pipeline('saved_model.pkl')
                self.predict_btn.configure(state="normal")
            except Exception as e:
                print(f"Failed to load saved model: {e}")

    def load_data(self):
        file_path = filedialog.askopenfilename(
            title="Select Training Data",
            filetypes=(("CSV Files", "*.csv"), ("All Files", "*.*"))
        )
        if file_path:
            try:
                self.df = pd.read_csv(file_path)
                filename = file_path.split("/")[-1]
                self.file_label.configure(text=f"Loaded: {filename}")
                
                columns = list(self.df.columns)
                self.target_dropdown.configure(values=columns)
                if columns:
                    self.target_dropdown.set(columns[-1])
                
                for cb in self.feature_checkboxes.values():
                    cb.destroy()
                self.feature_checkboxes.clear()
                
                for i, col in enumerate(columns):
                    var = ctk.BooleanVar(value=True)
                    cb = ctk.CTkCheckBox(self.features_scroll_frame, text=col, variable=var)
                    cb.grid(row=i, column=0, padx=10, pady=5, sticky="w")
                    self.feature_checkboxes[col] = var
                    
                self.run_btn.configure(state="normal")
                messagebox.showinfo("Success", "Data loaded! Please select your Target and Features.")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to read CSV:\n{e}")

    def run_analysis(self):
        if self.df is None:
            return
            
        target_col = self.target_var.get()
        feature_cols = [col for col, var in self.feature_checkboxes.items() if var.get()]
        
        if not target_col:
            messagebox.showwarning("Warning", "Please select a target variable.")
            return
        if not feature_cols:
            messagebox.showwarning("Warning", "Please select at least one feature/tactic variable.")
            return
        if target_col in feature_cols:
            messagebox.showwarning("Warning", "The target variable cannot also be in the feature list. Please uncheck it.")
            return

        try:
            # Perform ML analysis
            results = analyze_campaign_data(self.df, target_col, feature_cols)
            
            # Save pipeline for predictions
            self.pipeline = {
                "model": results["model"],
                "scaler": results["scaler"],
                "train_columns": results["train_columns"],
                "label_encoder": results["label_encoder"],
                "feature_cols": feature_cols
            }
            
            # Update UI
            self.results_text.delete(1.0, "end")
            self.current_report_text = results["report_text"]
            self.results_text.insert("end", self.current_report_text)
            
            self.save_btn.configure(state="normal")
            self.predict_btn.configure(state="normal") # Unlock Prediction
            
            self.draw_charts(results["importance_data"], results["confusion_matrix"], results["class_names"])
            messagebox.showinfo("Success", "Analysis complete! You can now apply these findings to new data.")
        except Exception as e:
            messagebox.showerror("Analysis Error", str(e))

    def predict_data_workflow(self):
        if not self.pipeline:
            messagebox.showwarning("Warning", "No model is currently loaded. Please train a model first.")
            return
            
        file_path = filedialog.askopenfilename(
            title="Select New Data for Prediction (CSV)",
            filetypes=(("CSV Files", "*.csv"), ("All Files", "*.*"))
        )
        if not file_path:
            return
            
        try:
            new_df = pd.read_csv(file_path)
            
            # Generate predictions
            result_df = predict_new_data(
                new_df, 
                self.pipeline["feature_cols"], 
                self.pipeline["model"], 
                self.pipeline["scaler"], 
                self.pipeline["train_columns"], 
                self.pipeline["label_encoder"]
            )
            
            # Prompt user to save the results
            save_path = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
                title="Save Predictions CSV",
                initialfile="predictions_output.csv"
            )
            if save_path:
                result_df.to_csv(save_path, index=False)
                messagebox.showinfo("Success", f"Predictions successfully generated and saved to:\n{os.path.basename(save_path)}")
                
        except Exception as e:
            messagebox.showerror("Prediction Error", str(e))

    def draw_charts(self, importance_data, cm, class_names):
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
            
        if not importance_data:
            return

        plt.style.use('dark_background')
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
        fig.patch.set_facecolor('#2b2b2b')
        
        # Limit to Top 10 features to prevent crowding
        top_n = min(10, len(importance_data))
        features = [item[0].replace('_', ' ').title() for item in importance_data[:top_n]]
        scores = [item[1] for item in importance_data[:top_n]]

        colors = ['#2ecc71' if i == 0 else '#3498db' for i in range(len(features))]
        
        ax1.bar(features, scores, color=colors)
        ax1.set_title('Most Effective Tactics', fontsize=12, pad=10)
        ax1.set_ylabel('Importance Score')
        ax1.set_xticks(range(len(features)))
        ax1.set_xticklabels(features, rotation=45, ha='right', fontsize=9)
        ax1.set_facecolor('#2b2b2b')

        disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=class_names)
        disp.plot(ax=ax2, cmap='Blues', colorbar=False, xticks_rotation='vertical')
        
        if len(class_names) > 5:
            ax2.tick_params(axis='both', labelsize=8)
            
        ax2.set_title('Confusion Matrix', fontsize=12, pad=10)
        ax2.set_facecolor('#2b2b2b')

        plt.tight_layout()

        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True, padx=5, pady=5)

    def save_report(self):
        if not self.current_report_text:
            return
            
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            title="Save Analysis Report"
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as file:
                    file.write(self.current_report_text)
                messagebox.showinfo("Success", f"Report successfully saved to:\n{os.path.basename(file_path)}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file:\n{e}")

if __name__ == "__main__":
    app = CampaignAnalyzerApp()
    app.mainloop()
