import csv
import os
from fpdf import FPDF
from tkinter import messagebox

class ExportService:
    @staticmethod
    def export_csv(filepath, data):
        if not data:
            messagebox.showwarning("Export Empty", "No data available to export.")
            return False
            
        try:
            with open(filepath, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=data[0].keys())
                writer.writeheader()
                writer.writerows(data)
            return True
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export CSV: {e}")
            return False
            
    @staticmethod
    def export_pdf(filepath, data):
        if not data:
            messagebox.showwarning("Export Empty", "No data available to export.")
            return False
            
        try:
            pdf = FPDF(orientation='L', unit='mm', format='A4')
            pdf.add_page()
            
            pdf.set_font('Helvetica', 'B', 16)
            pdf.cell(0, 10, 'Prediction History Report', ln=True, align='C')
            pdf.ln(5)
            
            # Table headers
            pdf.set_font('Helvetica', 'B', 10)
            headers = ['ID', 'Date', 'Price', 'Features (JSON Snippet)']
            widths = [15, 45, 40, 180]
            
            for i, header in enumerate(headers):
                pdf.cell(widths[i], 10, header, border=1)
            pdf.ln()
            
            # Rows
            pdf.set_font('Helvetica', '', 9)
            for row in data:
                pdf.cell(widths[0], 10, str(row.get('id', '')), border=1)
                pdf.cell(widths[1], 10, str(row.get('date_time', '')), border=1)
                
                price = row.get('predicted_price', 0)
                price_str = f"{float(price):,.2f}"
                pdf.cell(widths[2], 10, price_str, border=1)
                
                features_str = str(row.get('features_json', '{}'))
                if len(features_str) > 80:
                    features_str = features_str[:77] + "..."
                pdf.cell(widths[3], 10, features_str, border=1)
                pdf.ln()
                
            pdf.output(filepath)
            return True
            
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export PDF: {e}")
            return False

    @staticmethod
    def export_charts(folder_path, figures_dict):
        if not figures_dict:
            return False
        
        try:
            for name, fig in figures_dict.items():
                safe_name = name.replace(" ", "_").lower()
                filepath = os.path.join(folder_path, f"{safe_name}.png")
                fig.savefig(filepath)
            return True
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export charts: {e}")
            return False
