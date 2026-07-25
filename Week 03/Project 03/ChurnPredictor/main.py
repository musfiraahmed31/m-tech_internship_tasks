import sys
import os

print("Starting main.py...")

try:
    from PyQt5.QtWidgets import QApplication
    from gui.styles import AI_THEME
    print("PyQt5 imported successfully.")
except Exception as e:
    print(f"Failed to import PyQt5: {e}")
    sys.exit(1)

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from gui.main_window import PredictorGUI
    print("PredictorGUI imported successfully.")
except Exception as e:
    print(f"Failed to import PredictorGUI: {e}")
    sys.exit(1)

if __name__ == "__main__":
    print("Initializing QApplication...")
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setStyleSheet(AI_THEME)
    
    print("Creating PredictorGUI window...")
    window = PredictorGUI()
    
    print("Showing window...")
    window.show()
    
    print("Entering application event loop...")
    sys.exit(app.exec_())
