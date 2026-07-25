import os
from tkinter import messagebox, filedialog
from database.db_service import DBService
from utils.search_filter_service import SearchFilterService
from utils.export_service import ExportService

class HistoryController:
    def __init__(self, view, app_state):
        self.view = view
        self.app_state = app_state
        
        self.db_service = DBService()
        self.full_data = []
        self.filtered_data = []
        self.sort_col = "id"
        self.sort_desc = True
        
        # Bindings
        self.view.refresh_btn.configure(command=self.load_data)
        self.view.search_btn.configure(command=self.apply_filters)
        
        self.view.delete_btn.configure(command=self.delete_selected)
        self.view.delete_all_btn.configure(command=self.delete_all)
        
        self.view.export_csv_btn.configure(command=self.export_csv)
        self.view.export_pdf_btn.configure(command=self.export_pdf)
        self.view.print_btn.configure(command=self.export_pdf)  # Aliasing Print to PDF for now
        
        self.view.tree.bind('<<TreeviewSelect>>', self.on_row_select)
        
        for col in self.view.tree['columns']:
            self.view.tree.heading(col, command=lambda c=col: self.sort_by_column(c))
            
        self.load_data()
        
    def load_data(self):
        try:
            self.full_data = self.db_service.get_all_predictions()
            self.populate_filter_dropdowns()
            self.apply_filters()
            self.view.db_status_lbl.config(text="Database Status: Connected", bootstyle="success")
        except Exception as e:
            self.view.db_status_lbl.config(text=f"Database Status: Error - {e}", bootstyle="danger")
            
    def populate_filter_dropdowns(self):
        pass
        
    def reset_filters(self):
        self.view.search_var.set("")
        self.apply_filters()
        
    def apply_filters(self):
        search = self.view.search_var.get().lower()
        
        if search:
            self.filtered_data = [
                row for row in self.full_data 
                if search in str(row).lower()
            ]
        else:
            self.filtered_data = self.full_data.copy()
        
        self.filtered_data = SearchFilterService.sort_data(
            self.filtered_data, self.sort_col, reverse=self.sort_desc
        )
        
        self.update_table()
        self.update_summary()
        
    def sort_by_column(self, col):
        if self.sort_col == col:
            self.sort_desc = not self.sort_desc
        else:
            self.sort_col = col
            self.sort_desc = False
            
        # Update heading indicators
        for c in self.view.tree['columns']:
            text = self.view.tree.heading(c, 'text').replace(' ▲', '').replace(' ▼', '')
            if c == self.sort_col:
                text += ' ▼' if self.sort_desc else ' ▲'
            self.view.tree.heading(c, text=text)
            
        self.apply_filters()
        
    def update_table(self):
        # Clear existing
        for item in self.view.tree.get_children():
            self.view.tree.delete(item)
            
        # Insert new
        import json
        for i, row in enumerate(self.filtered_data):
            tags = ('even',) if i % 2 == 0 else ('odd',)
            price_str = f"{float(row.get('predicted_price', 0)):,.2f}"
            
            # Re-serialize features for the table view
            features_json = row.get('features_json', '{}')
            
            values = (
                row.get('id', ''),
                row.get('date_time', ''),
                price_str,
                features_json
            )
            self.view.tree.insert('', 'end', iid=str(row.get('id')), values=values, tags=tags)
            
        self.view.tree.tag_configure('even', background='#f9f9f9', foreground='black')
        self.view.tree.tag_configure('odd', background='#ffffff', foreground='black')
        
        total = len(self.full_data)
        showing = len(self.filtered_data)
        self.view.records_lbl.config(text=f"Total Records: {total} | Showing: {showing} | Selected: 0")
        
    def update_summary(self):
        if not self.filtered_data:
            self.view.summary_labels["Total Predictions"].config(text="0")
            self.view.summary_labels["Highest Price"].config(text="0")
            self.view.summary_labels["Lowest Price"].config(text="0")
            self.view.summary_labels["Average Price"].config(text="0")
            return
            
        prices = [float(r.get('predicted_price', 0)) for r in self.filtered_data]
        
        self.view.summary_labels["Total Predictions"].config(text=str(len(prices)))
        self.view.summary_labels["Highest Price"].config(text=f"{max(prices):,.0f}")
        self.view.summary_labels["Lowest Price"].config(text=f"{min(prices):,.0f}")
        self.view.summary_labels["Average Price"].config(text=f"{sum(prices)/len(prices):,.0f}")
        
    def on_row_select(self, event):
        selected = self.view.tree.selection()
        
        total = len(self.full_data)
        showing = len(self.filtered_data)
        self.view.records_lbl.config(text=f"Total Records: {total} | Showing: {showing} | Selected: {len(selected)}")
        
        if len(selected) == 1:
            iid = selected[0]
            row = next((r for r in self.filtered_data if str(r.get('id')) == iid), None)
            if row:
                price_str = f"{float(row.get('predicted_price', 0)):,.2f}"
                self.view.detail_vars["Prediction ID"].config(text=str(row.get('id', '')))
                self.view.detail_vars["Date"].config(text=str(row.get('date_time', '')))
                self.view.detail_vars["Model Used"].config(text="Machine Learning Model")
                self.view.detail_vars["Predicted Value"].config(text=price_str, bootstyle="success", font=("Helvetica", 12, "bold"))
                
                # Render JSON nicely
                import json
                try:
                    f_dict = json.loads(row.get('features_json', '{}'))
                    formatted_json = json.dumps(f_dict, indent=2)
                except:
                    formatted_json = str(row.get('features_json', '{}'))
                    
                self.view.features_txt.config(state="normal")
                self.view.features_txt.delete("1.0", "end")
                self.view.features_txt.insert("1.0", formatted_json)
                self.view.features_txt.config(state="disabled")
                
    def delete_selected(self):
        selected = self.view.tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select records to delete.")
            return
            
        if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete {len(selected)} records?"):
            for iid in selected:
                self.db_service.delete_prediction(int(iid))
            self.load_data()
            
    def delete_all(self):
        if not self.full_data:
            return
            
        if messagebox.askyesno("Confirm Delete All", "Are you sure you want to permanently delete ALL history records?"):
            self.db_service.delete_all_predictions()
            self.load_data()
            
    def export_csv(self):
        if not self.filtered_data:
            return
            
        filepath = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")],
            title="Save History as CSV"
        )
        if filepath:
            if ExportService.export_csv(filepath, self.filtered_data):
                messagebox.showinfo("Export Successful", f"Data exported to {filepath}")
                
    def export_pdf(self):
        if not self.filtered_data:
            return
            
        filepath = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF Files", "*.pdf")],
            title="Save History as PDF"
        )
        if filepath:
            if ExportService.export_pdf(filepath, self.filtered_data):
                messagebox.showinfo("Export Successful", f"Data exported to {filepath}")
