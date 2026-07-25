import sys
import os
import pandas as pd
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QLabel, QComboBox, QDoubleSpinBox, QSpinBox, 
    QPushButton, QMessageBox, QFrame, QSplitter,
    QTabWidget, QFileDialog, QTableWidget, QTableWidgetItem, QHeaderView,
    QProgressBar
)
from PyQt5.QtGui import QFont, QPixmap
from PyQt5.QtCore import Qt, QTimer
import joblib

# Matplotlib integration
import matplotlib
matplotlib.use('Qt5Agg')
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

# Add parent directory to path to import utils
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.preprocess import DataPreprocessor

class MplCanvas(FigureCanvas):
    def __init__(self, parent=None, width=5, height=4, dpi=100):
        fig = Figure(figsize=(width, height), dpi=dpi)
        # Match the sleek dark theme
        fig.patch.set_facecolor('#1E1E2A')
        self.axes = fig.add_subplot(111)
        self.axes.set_facecolor('#1E1E2A')
        
        # Style the axes
        self.axes.tick_params(colors='white')
        self.axes.xaxis.label.set_color('white')
        self.axes.yaxis.label.set_color('white')
        self.axes.title.set_color('white')
        
        # Remove top and right borders for a cleaner look
        self.axes.spines['top'].set_visible(False)
        self.axes.spines['right'].set_visible(False)
        self.axes.spines['bottom'].set_color('#333344')
        self.axes.spines['left'].set_color('#333344')
        
        super(MplCanvas, self).__init__(fig)

class PredictorGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Churn Predictor (XGBoost) - v3")
        self.setGeometry(100, 100, 1200, 800)
        
        self.model = None
        self.preprocessor = None
        self.batch_file_path = None
        self.batch_output_df = None
        
        self.upload_timer = QTimer()
        self.upload_timer.timeout.connect(self.update_progress)
        self.upload_progress = 0
        
        self.load_models()
        self.init_ui()
        
    def load_models(self):
        try:
            model_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'models', 'xgboost_model.joblib')
            prep_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'models', 'preprocessor.joblib')
            
            if os.path.exists(model_path) and os.path.exists(prep_path):
                self.model = joblib.load(model_path)
                self.preprocessor = DataPreprocessor.load(prep_path)
            else:
                print("Models not found. Please train the model first.")
        except Exception as e:
            print(f"Error loading models: {e}")

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        self.tabs = QTabWidget()
        self.tab_single = QWidget()
        self.tab_batch = QWidget()
        
        self.tabs.addTab(self.tab_single, "Single Prediction")
        self.tabs.addTab(self.tab_batch, "Batch Prediction (CSV)")
        
        main_layout.addWidget(self.tabs)
        
        self.init_single_tab()
        self.init_batch_tab()

    def init_single_tab(self):
        layout = QHBoxLayout(self.tab_single)
        
        left_panel = QFrame()
        left_layout = QVBoxLayout(left_panel)
        
        title_label = QLabel("Customer Details")
        title_label.setObjectName("title_label")
        title_label.setFont(QFont("Segoe UI", 16, QFont.Bold))
        left_layout.addWidget(title_label)
        
        self.inputs = {}
        self.add_dropdown(left_layout, "gender", ["Male", "Female"])
        self.add_dropdown(left_layout, "Partner", ["Yes", "No"])
        self.add_dropdown(left_layout, "Dependents", ["Yes", "No"])
        self.add_numeric_input(left_layout, "tenure", 0, 100, is_int=True)
        self.add_dropdown(left_layout, "InternetService", ["DSL", "Fiber optic", "No"])
        self.add_dropdown(left_layout, "Contract", ["Month-to-month", "One year", "Two year"])
        self.add_numeric_input(left_layout, "MonthlyCharges", 0.0, 500.0)
        self.add_numeric_input(left_layout, "TotalCharges", 0.0, 10000.0)
        
        self.predict_btn = QPushButton("Predict Risk")
        self.predict_btn.setObjectName("predict_btn")
        self.predict_btn.clicked.connect(self.make_prediction)
        left_layout.addWidget(self.predict_btn)
        
        self.result_label = QLabel("Prediction: Ready")
        self.result_label.setFont(QFont("Segoe UI", 14, QFont.Bold))
        self.result_label.setAlignment(Qt.AlignCenter)
        left_layout.addWidget(self.result_label)
        
        left_layout.addStretch()
        
        right_panel = QFrame()
        right_layout = QVBoxLayout(right_panel)
        
        analytics_title = QLabel("Model Analytics")
        analytics_title.setObjectName("title_label")
        analytics_title.setFont(QFont("Segoe UI", 16, QFont.Bold))
        right_layout.addWidget(analytics_title)
        
        self.plot_label = QLabel()
        self.plot_label.setAlignment(Qt.AlignCenter)
        self.load_plot()
        right_layout.addWidget(self.plot_label)
        right_layout.addStretch()
        
        splitter = QSplitter(Qt.Horizontal)
        splitter.addWidget(left_panel)
        splitter.addWidget(right_panel)
        splitter.setSizes([400, 600])
        layout.addWidget(splitter)
        
    def init_batch_tab(self):
        layout = QVBoxLayout(self.tab_batch)
        
        title_label = QLabel("Batch Prediction Dashboard")
        title_label.setObjectName("title_label")
        title_label.setFont(QFont("Segoe UI", 18, QFont.Bold))
        title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(title_label)
        
        desc_label = QLabel("Upload a CSV file to process predictions, visualize results, and export data.")
        desc_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(desc_label)
        
        layout.addSpacing(10)
        
        # Upload Section
        file_layout = QHBoxLayout()
        self.file_path_label = QLabel("No file selected.")
        self.browse_btn = QPushButton("Browse CSV")
        self.browse_btn.clicked.connect(self.browse_file)
        file_layout.addWidget(self.file_path_label)
        file_layout.addWidget(self.browse_btn)
        layout.addLayout(file_layout)
        
        # Progress Bar Section
        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 100)
        self.progress_bar.hide()
        layout.addWidget(self.progress_bar)
        
        self.upload_status_label = QLabel("")
        self.upload_status_label.setAlignment(Qt.AlignCenter)
        self.upload_status_label.setFont(QFont("Segoe UI", 11, QFont.Bold))
        self.upload_status_label.hide()
        layout.addWidget(self.upload_status_label)
        
        # Run Button
        self.batch_predict_btn = QPushButton("Run Batch Prediction")
        self.batch_predict_btn.setObjectName("batch_predict_btn")
        self.batch_predict_btn.clicked.connect(self.run_batch_prediction)
        self.batch_predict_btn.hide()
        layout.addWidget(self.batch_predict_btn)
        
        # Data Filter Buttons
        self.filter_widget = QWidget()
        self.filter_widget.hide()
        filter_layout = QHBoxLayout(self.filter_widget)
        filter_layout.setContentsMargins(0, 0, 0, 0)
        
        self.filter_mode = "All"
        
        self.btn_filter_all = QPushButton("Show All")
        self.btn_filter_churn = QPushButton("Show Churn Only")
        self.btn_filter_retained = QPushButton("Show Retained Only")
        
        self.btn_filter_all.clicked.connect(lambda: self.apply_filter("All"))
        self.btn_filter_churn.clicked.connect(lambda: self.apply_filter("Churn"))
        self.btn_filter_retained.clicked.connect(lambda: self.apply_filter("Retained"))
        
        filter_layout.addWidget(self.btn_filter_all)
        filter_layout.addWidget(self.btn_filter_churn)
        filter_layout.addWidget(self.btn_filter_retained)
        
        layout.addWidget(self.filter_widget)
        
        # Main Content Splitter (Table + Graph)
        self.content_splitter = QSplitter(Qt.Horizontal)
        
        self.results_table = QTableWidget()
        self.content_splitter.addWidget(self.results_table)
        
        self.canvas = MplCanvas(self, width=5, height=4, dpi=100)
        self.content_splitter.addWidget(self.canvas)
        
        self.content_splitter.setSizes([700, 400])
        self.content_splitter.hide()
        layout.addWidget(self.content_splitter)
        
        # Summary & Export Area
        self.bottom_frame = QFrame()
        self.bottom_frame.hide()
        bottom_layout = QHBoxLayout(self.bottom_frame)
        
        self.summary_text = QLabel("")
        self.summary_text.setFont(QFont("Segoe UI", 12, QFont.Bold))
        bottom_layout.addWidget(self.summary_text)
        
        self.export_btn = QPushButton("Export Filtered Data")
        self.export_btn.setObjectName("export_btn")
        self.export_btn.clicked.connect(self.export_results)
        bottom_layout.addWidget(self.export_btn)
        
        layout.addWidget(self.bottom_frame)

    def browse_file(self):
        options = QFileDialog.Options()
        file_name, _ = QFileDialog.getOpenFileName(self, "Select Dataset", "", "CSV Files (*.csv);;All Files (*)", options=options)
        if file_name:
            self.batch_file_path = file_name
            self.file_path_label.setText(file_name)
            
            self.batch_predict_btn.hide()
            self.content_splitter.hide()
            self.filter_widget.hide()
            self.bottom_frame.hide()
            
            self.upload_progress = 0
            self.progress_bar.setValue(0)
            self.progress_bar.show()
            self.upload_status_label.setText("Reading CSV File...")
            self.upload_status_label.setStyleSheet("color: #00E5FF;")
            self.upload_status_label.show()
            
            self.upload_timer.start(10) 

    def update_progress(self):
        self.upload_progress += 2
        self.progress_bar.setValue(self.upload_progress)
        
        if self.upload_progress >= 100:
            self.upload_timer.stop()
            self.upload_status_label.setText("✅ CSV File Loaded!")
            self.upload_status_label.setStyleSheet("color: #50FA7B;")
            self.batch_predict_btn.show()
            self.batch_predict_btn.setEnabled(True)

    def run_batch_prediction(self):
        if not self.model or not self.preprocessor:
            QMessageBox.warning(self, "Error", "Model not loaded. Please train the model first.")
            return
            
        try:
            self.batch_predict_btn.setText("Generating Predictions...")
            QApplication.processEvents()
            
            df = pd.read_csv(self.batch_file_path)
            output_df = df.copy()
            
            processed_df = self.preprocessor.transform(df)
            expected_features = self.model.feature_names_in_
            for col in expected_features:
                if col not in processed_df.columns:
                    processed_df[col] = 0
            processed_df = processed_df[expected_features]
            
            predictions = self.model.predict(processed_df)
            probabilities = self.model.predict_proba(processed_df)[:, 1]
            
            # Renamed 'No Churn' to 'Retained'
            pred_labels = ["Churn" if p > 0.5 else "Retained" for p in probabilities]
            
            output_df['Predicted_Churn'] = pred_labels
            output_df['Churn_Probability'] = probabilities.round(4)
            
            self.batch_output_df = output_df
            
            self.filter_mode = "All"
            self.filter_widget.show()
            self.apply_filter("All")
            
            self.content_splitter.show()
            self.bottom_frame.show()
            self.batch_predict_btn.setText("Run Batch Prediction")
            
        except Exception as e:
            self.batch_predict_btn.setText("Run Batch Prediction")
            QMessageBox.critical(self, "Prediction Error", f"An error occurred:\n{str(e)}")

    def apply_filter(self, mode=None):
        if self.batch_output_df is None: return
        if mode: self.filter_mode = mode
        
        # Reset button styles
        self.btn_filter_all.setStyleSheet("")
        self.btn_filter_churn.setStyleSheet("")
        self.btn_filter_retained.setStyleSheet("")
        
        if self.filter_mode == "All":
            filtered_df = self.batch_output_df
            self.btn_filter_all.setStyleSheet("background-color: #00E5FF; color: black; font-weight: bold;")
        elif self.filter_mode == "Churn":
            filtered_df = self.batch_output_df[self.batch_output_df['Predicted_Churn'] == 'Churn']
            self.btn_filter_churn.setStyleSheet("background-color: #FF5555; color: white; font-weight: bold;")
        else:
            filtered_df = self.batch_output_df[self.batch_output_df['Predicted_Churn'] == 'Retained']
            self.btn_filter_retained.setStyleSheet("background-color: #50FA7B; color: black; font-weight: bold;")
            
        self.populate_table(filtered_df)
        self.update_graph(filtered_df)
        
        # Update summary text based on filtered subset vs total
        total = len(self.batch_output_df)
        showing = len(filtered_df)
        self.summary_text.setText(f"Showing {showing} / {total} records")

    def populate_table(self, df):
        display_limit = min(500, len(df))
        display_df = df.head(display_limit)
        
        self.results_table.setRowCount(len(display_df))
        self.results_table.setColumnCount(len(display_df.columns))
        self.results_table.setHorizontalHeaderLabels(display_df.columns)
        
        for i in range(len(display_df)):
            for j, col_name in enumerate(display_df.columns):
                val = str(display_df.iloc[i, j])
                item = QTableWidgetItem(val)
                
                if col_name == 'Predicted_Churn':
                    if val == "Churn":
                        item.setBackground(Qt.red)
                        item.setForeground(Qt.white)
                    else:
                        item.setBackground(Qt.green)
                        item.setForeground(Qt.black)
                        
                self.results_table.setItem(i, j, item)
        
        self.results_table.resizeColumnsToContents()

    def update_graph(self, df):
        self.canvas.axes.clear()
        
        churn_count = len(df[df['Predicted_Churn'] == 'Churn'])
        retained_count = len(df[df['Predicted_Churn'] == 'Retained'])
        
        labels = []
        counts = []
        colors = []
        
        # Determine which bars to show based on filter
        if self.filter_mode in ["All", "Churn"]:
            labels.append('Churn')
            counts.append(churn_count)
            colors.append('#FF5555') # Red
            
        if self.filter_mode in ["All", "Retained"]:
            labels.append('Retained')
            counts.append(retained_count)
            colors.append('#50FA7B') # Green
            
        bars = self.canvas.axes.bar(labels, counts, color=colors, width=0.5)
        
        # Add values on top of bars
        for bar in bars:
            height = bar.get_height()
            self.canvas.axes.text(bar.get_x() + bar.get_width()/2., height + (max(counts)*0.01 if counts and max(counts)>0 else 0),
                    f'{int(height)}',
                    ha='center', va='bottom', color='white', fontweight='bold')
            
        self.canvas.axes.set_title('Prediction Distribution', color='#00E5FF', pad=15, fontweight='bold', fontsize=12)
        self.canvas.axes.set_ylabel('Number of Customers', color='#8888A0')
        self.canvas.draw()

    def export_results(self):
        if self.batch_output_df is None:
            return
            
        # Export only the FILTERED data
        if self.filter_mode == "All":
            df_to_export = self.batch_output_df
            suffix = "_all"
        elif self.filter_mode == "Churn":
            df_to_export = self.batch_output_df[self.batch_output_df['Predicted_Churn'] == 'Churn']
            suffix = "_churn_only"
        else:
            df_to_export = self.batch_output_df[self.batch_output_df['Predicted_Churn'] == 'Retained']
            suffix = "_retained_only"
            
        options = QFileDialog.Options()
        base_name = os.path.basename(self.batch_file_path)
        name, ext = os.path.splitext(base_name)
        default_name = f"{name}{suffix}_predictions{ext}"
        
        save_path, _ = QFileDialog.getSaveFileName(self, "Export Predictions", default_name, "CSV Files (*.csv)", options=options)
        
        if save_path:
            try:
                df_to_export.to_csv(save_path, index=False)
                QMessageBox.information(self, "Export Successful", f"Results successfully exported to:\n{save_path}")
            except Exception as e:
                QMessageBox.critical(self, "Export Error", f"Failed to save file:\n{str(e)}")

    def add_dropdown(self, layout, name, options):
        h_layout = QHBoxLayout()
        label = QLabel(name + ":")
        label.setFixedWidth(120)
        combo = QComboBox()
        combo.addItems(options)
        self.inputs[name] = combo
        h_layout.addWidget(label)
        h_layout.addWidget(combo)
        layout.addLayout(h_layout)
        
    def add_numeric_input(self, layout, name, min_val, max_val, is_int=False):
        h_layout = QHBoxLayout()
        label = QLabel(name + ":")
        label.setFixedWidth(120)
        if is_int:
            spinbox = QSpinBox()
        else:
            spinbox = QDoubleSpinBox()
        
        spinbox.setRange(min_val, max_val)
        spinbox.setMaximumWidth(200)
        self.inputs[name] = spinbox
        h_layout.addWidget(label)
        h_layout.addWidget(spinbox)
        layout.addLayout(h_layout)
        
    def load_plot(self):
        plot_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'models', 'feature_importance.png')
        if os.path.exists(plot_path):
            pixmap = QPixmap(plot_path)
            scaled_pixmap = pixmap.scaled(550, 450, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            self.plot_label.setPixmap(scaled_pixmap)
        else:
            self.plot_label.setText("Plot will be available after training the model.")
            
    def make_prediction(self):
        if not self.model or not self.preprocessor:
            QMessageBox.warning(self, "Error", "Model not loaded. Please train the model first.")
            return
            
        try:
            # Collect data
            data = {}
            for name, widget in self.inputs.items():
                if isinstance(widget, QComboBox):
                    data[name] = widget.currentText()
                elif isinstance(widget, QSpinBox) or isinstance(widget, QDoubleSpinBox):
                    data[name] = widget.value()
                    
            df = pd.DataFrame([data])
            
            processed_df = self.preprocessor.transform(df)
            
            prob = self.model.predict_proba(processed_df)[0][1]
            pred = "Churn" if prob > 0.5 else "Retained"
            
            if pred == "Churn":
                self.result_label.setText(f"Prediction: {pred} (Prob: {prob:.2f})")
                self.result_label.setStyleSheet("color: #FF5555; padding: 10px; border: 2px solid #FF5555; border-radius: 8px;")
            else:
                self.result_label.setText(f"Prediction: {pred} (Prob: {prob:.2f})")
                self.result_label.setStyleSheet("color: #50FA7B; padding: 10px; border: 2px solid #50FA7B; border-radius: 8px;")
                
        except Exception as e:
            QMessageBox.critical(self, "Prediction Error", f"An error occurred: {str(e)}")
