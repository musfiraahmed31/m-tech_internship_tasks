import tkinter.messagebox as messagebox

class NotificationService:
    @staticmethod
    def show_success(title, msg):
        messagebox.showinfo(title, msg)
            
    @staticmethod
    def show_error(title, msg):
        messagebox.showerror(title, msg)
            
    @staticmethod
    def show_warning(title, msg):
        messagebox.showwarning(title, msg)
