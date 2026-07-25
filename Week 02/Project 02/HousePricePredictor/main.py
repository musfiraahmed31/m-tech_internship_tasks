print("Starting main.py execution...")
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from ui.main_view import MainView
from utils.helpers import center_window

class HousePricePredictorApp:
    def __init__(self, master):
        self.master = master
        self.master.title("House Price Predictor (v3)")
        
        # Set Window Size and Center it on screen
        center_window(self.master, 1400, 850)
        
        # Set a minimum size to maintain responsive layout integrity
        self.master.minsize(1000, 600)
        
        # Initialize Main View (which handles Sidebar, Header, Dashboard, Status Bar)
        self.main_view = MainView(self.master)

def main():
    # Use ttkbootstrap for modern theming
    # darkly provides a professional business dashboard appearance
    app = ttk.Window(themename="darkly")
    HousePricePredictorApp(app)
    app.mainloop()

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        import traceback, sys
        with open("error.log", "w") as f:
            f.write(traceback.format_exc())
        print(f"CRITICAL ERROR: {e}", file=sys.stderr)
        sys.exit(1)
