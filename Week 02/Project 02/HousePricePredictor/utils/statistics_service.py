import pandas as pd

class StatisticsService:
    @staticmethod
    def calculate_summary(data):
        if not data:
            return {
                "Total Predictions": "0",
                "Average House Price": "Rs. 0",
                "Highest House Price": "Rs. 0",
                "Lowest House Price": "Rs. 0",
                "Total Locations": "0",
                "Most Expensive Location": "N/A",
                "Least Expensive Location": "N/A",
                "Most Common Property Type": "N/A",
                "Average Area": "0 sq ft",
                "Average Bedrooms": "0",
                "Average Bathrooms": "0",
                "Average Parking": "0"
            }
            
        df = pd.DataFrame(data)
        df['predicted_price'] = pd.to_numeric(df['predicted_price'], errors='coerce')
        
        avg_price = df['predicted_price'].mean()
        max_price = df['predicted_price'].max()
        min_price = df['predicted_price'].min()
        
        # Location stats
        total_locations = df['location'].nunique()
        loc_group = df.groupby('location')['predicted_price'].mean()
        most_exp_loc = loc_group.idxmax() if not loc_group.empty else "N/A"
        least_exp_loc = loc_group.idxmin() if not loc_group.empty else "N/A"
        
        # Property stats
        most_common_prop = df['property_type'].mode()[0] if not df['property_type'].empty else "N/A"
        
        # Averages
        avg_area = df['area'].mean() if 'area' in df.columns else 0
        avg_beds = df['bedrooms'].mean() if 'bedrooms' in df.columns else 0
        avg_baths = df['bathrooms'].mean() if 'bathrooms' in df.columns else 0
        avg_park = df['parking'].mean() if 'parking' in df.columns else 0
        
        return {
            "Total Predictions": f"{len(df)}",
            "Average House Price": f"Rs. {avg_price:,.0f}" if pd.notna(avg_price) else "Rs. 0",
            "Highest House Price": f"Rs. {max_price:,.0f}" if pd.notna(max_price) else "Rs. 0",
            "Lowest House Price": f"Rs. {min_price:,.0f}" if pd.notna(min_price) else "Rs. 0",
            "Total Locations": f"{total_locations}",
            "Most Expensive Location": most_exp_loc,
            "Least Expensive Location": least_exp_loc,
            "Most Common Property Type": most_common_prop,
            "Average Area": f"{avg_area:,.0f} sq ft",
            "Average Bedrooms": f"{avg_beds:.1f}",
            "Average Bathrooms": f"{avg_baths:.1f}",
            "Average Parking": f"{avg_park:.1f}"
        }
