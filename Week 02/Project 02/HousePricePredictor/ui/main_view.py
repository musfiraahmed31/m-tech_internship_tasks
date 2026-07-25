import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from .sidebar import Sidebar
from .header import Header
from .dashboard import Dashboard
from .run_prediction import RunPredictionPage
from .status_bar import StatusBar
from .history_page import HistoryPage
from utils.run_prediction_controller import RunPredictionController
from utils.history_controller import HistoryController
from utils.shortcut_manager import ShortcutManager
from utils.tooltip_manager import TooltipManager
from ui.loading_manager import LoadingManager
from utils.logging_service import LoggingService

class MainView(ttk.Frame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        
        LoggingService.setup_logging()
        LoggingService.info("Application starting...")
        
        # Initialize Loading Manager Singleton
        LoadingManager.get_instance(parent)
        self.pack(fill=BOTH, expand=True)
        
        # 1. Left Sidebar (Fixed Width 250px)
        self.sidebar = Sidebar(self, width=250, switch_callback=self.switch_view)
        self.sidebar.pack(side=LEFT, fill=Y)
        # Prevent sidebar from shrinking
        self.sidebar.pack_propagate(False)
        
        # Right Container for header, content, and status bar
        self.right_container = ttk.Frame(self)
        self.right_container.pack(side=LEFT, fill=BOTH, expand=True)
        
        # 2. Top Header
        self.header = Header(self.right_container)
        self.header.pack(side=TOP, fill=X)
        
        # 3. Main Content Area
        self.content_area = ttk.Frame(self.right_container)
        self.content_area.pack(side=TOP, fill=BOTH, expand=True)
        
        # Initialize Application State
        self.app_state = {"dataset_path": "", "model_trained": False, "target_col": ""}
        
        # Preload Views
        self.views = {}
        self.views["Dashboard"] = Dashboard(self.content_area)
        self.views["Run Prediction"] = RunPredictionPage(self.content_area)
        self.views["Prediction History"] = HistoryPage(self.content_area)
        
        # Initialize Controllers
        self.run_prediction_controller = RunPredictionController(self.views["Run Prediction"], self.app_state)
        self.history_controller = HistoryController(self.views["Prediction History"], self.app_state)
        
        self._apply_initial_theme()
        
        # 4. Bottom Status Bar
        self.status_bar = StatusBar(self.right_container)
        self.status_bar.pack(side=BOTTOM, fill=X)
        
        # Initially show welcome Dashboard
        self.current_view = None
        self.switch_view("Dashboard")
        
        self.shortcut_manager = ShortcutManager(parent, self)
        self._map_tooltips()
        
    def _map_tooltips(self):
        TooltipManager.add_tooltip(self.sidebar.btn_dashboard, "View Dashboard Metrics")
        TooltipManager.add_tooltip(self.sidebar.btn_predict, "Load Dataset and Make Predictions")
        TooltipManager.add_tooltip(self.sidebar.btn_history, "View Prediction History")
        
    def _apply_initial_theme(self):
        theme_name = "dark" # Default to dark theme for modern aesthetic
        root = self.winfo_toplevel()
        # Delay theme application slightly to ensure root is fully initialized
        root.after(100, lambda: self._set_theme(root, theme_name))
        
    def _set_theme(self, root, theme_name):
        if hasattr(root, 'style'):
            if theme_name.lower() == "light":
                root.style.theme_use("litera")
            elif theme_name.lower() == "dark":
                root.style.theme_use("darkly")

    def switch_view(self, view_name):
        if view_name not in self.views:
            print(f"View '{view_name}' is not implemented yet.")
            return
            
        if self.current_view:
            self.current_view.pack_forget()
            
        # Check model loaded status instantly whenever Predict page is accessed
        if view_name == "Run Prediction" and hasattr(self, 'run_prediction_controller'):
            self.run_prediction_controller.check_model_status()
            
        # Refresh Dashboard whenever accessed
        if view_name == "Dashboard":
            self.views["Dashboard"].refresh_stats()
            
        # Refresh history whenever History page is accessed
        if view_name == "Prediction History" and hasattr(self, 'history_controller'):
            self.history_controller.load_data()
            
        self.current_view = self.views[view_name]
        self.current_view.pack(fill=BOTH, expand=True)
        self.status_bar.update_page(view_name)
