class ValidationService:
    @staticmethod
    def is_positive_number(val_str):
        try:
            val = float(val_str)
            return val > 0
        except ValueError:
            return False
            
    @staticmethod
    def is_non_negative_integer(val_str):
        try:
            val = int(val_str)
            return val >= 0
        except ValueError:
            return False
            
    @staticmethod
    def is_positive_integer(val_str):
        try:
            val = int(val_str)
            return val >= 1
        except ValueError:
            return False

    @staticmethod
    def validate_predict_form(area, beds, baths, floors, age, park, loc, prop_type):
        errors = []
        if not ValidationService.is_positive_number(area):
            errors.append("Area must be a positive number (>0).")
        if not ValidationService.is_positive_integer(beds):
            errors.append("Bedrooms must be at least 1.")
        if not ValidationService.is_positive_integer(baths):
            errors.append("Bathrooms must be at least 1.")
        if not ValidationService.is_positive_integer(floors):
            errors.append("Floors must be at least 1.")
        if not ValidationService.is_non_negative_integer(age):
            errors.append("Age must be a non-negative integer.")
        if not ValidationService.is_non_negative_integer(park):
            errors.append("Parking must be a non-negative integer.")
        if not loc or loc == "Select...":
            errors.append("Location must be selected.")
        if not prop_type or prop_type == "Select...":
            errors.append("Property Type must be selected.")
            
        return errors
        
    @staticmethod
    def apply_error_style(widget, has_error):
        if has_error:
            widget.configure(bootstyle="danger")
        else:
            widget.configure(bootstyle="default")
