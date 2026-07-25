class SearchFilterService:
    @staticmethod
    def filter_data(data, search_term, location, prop_type, min_price, max_price):
        filtered = []
        for row in data:
            # Search across all values as string
            if search_term and search_term.lower() not in str(row.values()).lower():
                continue
                
            # Exact matches for comboboxes
            if location and location != "All" and str(row.get('location', '')) != location:
                continue
                
            if prop_type and prop_type != "All" and str(row.get('property_type', '')) != prop_type:
                continue
                
            # Price ranges
            price = float(row.get('predicted_price', 0))
            if min_price:
                try:
                    if price < float(min_price): continue
                except ValueError: pass
                
            if max_price:
                try:
                    if price > float(max_price): continue
                except ValueError: pass
                
            filtered.append(row)
            
        return filtered

    @staticmethod
    def sort_data(data, column_key, reverse=False):
        # Determine if numeric sort or string sort
        if not data:
            return data
            
        is_numeric = False
        if column_key in ['id', 'area', 'bedrooms', 'bathrooms', 'floors', 'age', 'parking', 'predicted_price']:
            is_numeric = True
            
        def sort_key(x):
            val = x.get(column_key, 0 if is_numeric else "")
            if is_numeric:
                try: return float(val)
                except ValueError: return 0.0
            return str(val).lower()
            
        return sorted(data, key=sort_key, reverse=reverse)
