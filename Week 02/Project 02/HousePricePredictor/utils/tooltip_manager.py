import ttkbootstrap as ttk
from ttkbootstrap.constants import *

class TooltipManager:
    @staticmethod
    def add_tooltip(widget, text):
        from ttkbootstrap import ToolTip
        ToolTip(widget, text=text, bootstyle="info", delay=500)
