class ShortcutManager:
    def __init__(self, root, main_view):
        self.root = root
        self.main_view = main_view
        self._bind_shortcuts()
        
    def _bind_shortcuts(self):
        self.root.bind("<Control-o>", lambda e: self._switch_and_load_dataset())
        self.root.bind("<Control-t>", lambda e: self.main_view.switch_view("Train Model"))
        self.root.bind("<Control-p>", lambda e: self.main_view.switch_view("Predict Price"))
        self.root.bind("<Control-e>", lambda e: self.main_view.switch_view("Reports"))
        self.root.bind("<Control-h>", lambda e: self.main_view.switch_view("Prediction History"))
        self.root.bind("<Control-q>", lambda e: self.root.quit())
        # F1 help could pop up about page
        self.root.bind("<F1>", lambda e: self.main_view.switch_view("About"))

    def _switch_and_load_dataset(self):
        self.main_view.switch_view("Dataset")
        # In a real scenario we could trigger the open dialog natively if we expose the controller
