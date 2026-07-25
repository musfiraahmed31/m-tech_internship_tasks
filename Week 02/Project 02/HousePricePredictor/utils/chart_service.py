import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.figure import Figure
import numpy as np

class ChartService:
    @staticmethod
    def get_price_distribution(data):
        fig = Figure(figsize=(5, 4), dpi=100)
        ax = fig.add_subplot(111)
        
        if data:
            df = pd.DataFrame(data)
            prices = pd.to_numeric(df['predicted_price'], errors='coerce').dropna()
            if not prices.empty:
                ax.hist(prices, bins=15, color='#3498db', edgecolor='black', alpha=0.7)
                
        ax.set_title('House Price Distribution', fontsize=12, pad=10)
        ax.set_xlabel('Predicted Price (Rs)', fontsize=9)
        ax.set_ylabel('Frequency', fontsize=9)
        ax.grid(axis='y', linestyle='--', alpha=0.7)
        fig.tight_layout()
        return fig
        
    @staticmethod
    def get_average_price_by_location(data):
        fig = Figure(figsize=(5, 4), dpi=100)
        ax = fig.add_subplot(111)
        
        if data:
            df = pd.DataFrame(data)
            df['predicted_price'] = pd.to_numeric(df['predicted_price'], errors='coerce')
            loc_avg = df.groupby('location')['predicted_price'].mean().sort_values(ascending=False).head(10) # top 10
            
            if not loc_avg.empty:
                ax.bar(loc_avg.index, loc_avg.values, color='#2ecc71')
                ax.tick_params(axis='x', rotation=45, labelsize=8)
                
        ax.set_title('Avg Price by Location (Top 10)', fontsize=12, pad=10)
        ax.set_ylabel('Avg Price (Rs)', fontsize=9)
        fig.tight_layout()
        return fig
        
    @staticmethod
    def get_property_type_distribution(data):
        fig = Figure(figsize=(5, 4), dpi=100)
        ax = fig.add_subplot(111)
        
        if data:
            df = pd.DataFrame(data)
            prop_counts = df['property_type'].value_counts()
            
            if not prop_counts.empty:
                ax.pie(prop_counts.values, labels=prop_counts.index, autopct='%1.1f%%', 
                       startangle=90, colors=['#9b59b6', '#3498db', '#e74c3c', '#f1c40f', '#1abc9c'])
                       
        ax.set_title('Property Type Distribution', fontsize=12, pad=10)
        fig.tight_layout()
        return fig
        
    @staticmethod
    def get_prediction_trend(data):
        fig = Figure(figsize=(5, 4), dpi=100)
        ax = fig.add_subplot(111)
        
        if data:
            df = pd.DataFrame(data)
            df['date_time'] = pd.to_datetime(df['date_time'], errors='coerce')
            df['predicted_price'] = pd.to_numeric(df['predicted_price'], errors='coerce')
            
            # Sort by date
            df = df.dropna(subset=['date_time', 'predicted_price']).sort_values('date_time')
            
            if not df.empty:
                if len(df) > 30:
                    df['date_only'] = df['date_time'].dt.date
                    trend = df.groupby('date_only')['predicted_price'].mean()
                    ax.plot(trend.index, trend.values, marker='o', color='#e74c3c', linestyle='-')
                    ax.tick_params(axis='x', rotation=45, labelsize=8)
                else:
                    ax.plot(df['date_time'], df['predicted_price'], marker='o', color='#e74c3c', linestyle='-')
                    ax.tick_params(axis='x', rotation=45, labelsize=8)
                    
        ax.set_title('Prediction Trend Over Time', fontsize=12, pad=10)
        ax.set_ylabel('Predicted Price (Rs)', fontsize=9)
        fig.tight_layout()
        return fig
        
    @staticmethod
    def get_bedrooms_vs_price(data):
        fig = Figure(figsize=(5, 4), dpi=100)
        ax = fig.add_subplot(111)
        
        if data:
            df = pd.DataFrame(data)
            df['predicted_price'] = pd.to_numeric(df['predicted_price'], errors='coerce')
            df['bedrooms'] = pd.to_numeric(df['bedrooms'], errors='coerce')
            
            df = df.dropna(subset=['predicted_price', 'bedrooms'])
            if not df.empty:
                ax.scatter(df['bedrooms'], df['predicted_price'], color='#f39c12', alpha=0.6, edgecolors='k')
                
        ax.set_title('Bedrooms vs Price', fontsize=12, pad=10)
        ax.set_xlabel('Bedrooms', fontsize=9)
        ax.set_ylabel('Price (Rs)', fontsize=9)
        ax.grid(True, linestyle='--', alpha=0.5)
        fig.tight_layout()
        return fig
        
    @staticmethod
    def get_model_performance(metrics_dict=None):
        fig = Figure(figsize=(5, 4), dpi=100)
        ax = fig.add_subplot(111)
        
        if metrics_dict and all(k in metrics_dict for k in ['MAE', 'MSE', 'RMSE', 'R2']):
            labels = ['MAE', 'RMSE']
            vals = [metrics_dict['MAE'], metrics_dict['RMSE']]
            
            bars = ax.bar(labels, vals, color=['#34495e', '#7f8c8d'])
            
            for bar in bars:
                yval = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2.0, yval, f'{yval:,.0f}', ha='center', va='bottom', fontsize=8)
                
            ax.set_title(f"Model Errors (R²: {metrics_dict['R2']:.4f})", fontsize=12, pad=10)
        else:
            ax.text(0.5, 0.5, "No metrics available", ha='center', va='center')
            ax.set_title('Model Performance', fontsize=12)
            
        fig.tight_layout()
        return fig
