def center_window(window, width, height):
    """
    Centers a tkinter window on the screen.
    """
    window.update_idletasks()
    
    # Get the screen dimensions
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    
    # Calculate x and y coordinates to center the window
    x = int((screen_width / 2) - (width / 2))
    y = int((screen_height / 2) - (height / 2))
    
    # Set window geometry
    window.geometry(f"{width}x{height}+{x}+{y}")
