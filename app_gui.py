import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

# Configuration
CONFIG_PATH = r"c:\Users\mousa\Desktop\python_labs\CarPricePredictor\CarPricePredictor\model_config.json"

class CarPriceApp:
    def __init__(self, root):
        self.root = root
        self.root.title("💰 Smart Car Valuator - مقيّم السيارات الذكي")
        self.root.geometry("500x600")
        self.root.configure(bg="#f0f2f5")

        # Load Model
        self.model = self.load_model()

        # Styles
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TLabel', background='#f0f2f5', font=('Helvetica', 12))
        style.configure('TButton', font=('Helvetica', 14, 'bold'), background='#4CAF50', foreground='white')
        style.configure('Header.TLabel', font=('Helvetica', 18, 'bold'), foreground='#333')

        # Header
        header = ttk.Label(root, text="🚗 نظام تقييم السيارات", style='Header.TLabel')
        header.pack(pady=20)

        # Form Frame
        frame = ttk.Frame(root, padding=20)
        frame.pack(fill='both', expand=True, padx=20)

        # Brand
        ttk.Label(frame, text="الشركة المصنعة (Brand):").pack(anchor='e', pady=5)
        self.brand_var = tk.StringVar()
        self.brand_combo = ttk.Combobox(frame, textvariable=self.brand_var)
        self.brand_combo['values'] = list(self.model['brand_values'].keys()) if self.model else []
        self.brand_combo.current(0)
        self.brand_combo.pack(fill='x', pady=5)

        # Year
        ttk.Label(frame, text="سنة الصنع (Year):").pack(anchor='e', pady=5)
        self.year_var = tk.IntVar(value=2024)
        self.year_spin = ttk.Spinbox(frame, from_=2010, to=2026, textvariable=self.year_var)
        self.year_spin.pack(fill='x', pady=5)

        # Mileage
        ttk.Label(frame, text="الممشى (Mileage - km):").pack(anchor='e', pady=5)
        self.mileage_var = tk.IntVar(value=50000)
        self.mileage_entry = ttk.Entry(frame, textvariable=self.mileage_var)
        self.mileage_entry.pack(fill='x', pady=5)

        # Condition
        ttk.Label(frame, text="حالة السيارة (Condition):").pack(anchor='e', pady=5)
        self.cond_var = tk.StringVar()
        self.cond_combo = ttk.Combobox(frame, textvariable=self.cond_var)
        self.cond_combo['values'] = ["Excellent", "Good", "Fair"]
        self.cond_combo.current(1)
        self.cond_combo.pack(fill='x', pady=5)

        # Button
        btn = tk.Button(root, text="احسب السعر المتوقع", command=self.calculate_price, 
                        bg="#4CAF50", fg="white", font=("Helvetica", 14, "bold"), pady=10)
        btn.pack(fill='x', padx=40, pady=30)

        # Result Label
        self.result_var = tk.StringVar()
        self.result_var.set("---")
        result_lbl = tk.Label(root, textvariable=self.result_var, font=("Helvetica", 24, "bold"), bg="#f0f2f5", fg="#333")
        result_lbl.pack(pady=10)

    def load_model(self):
        if not os.path.exists(CONFIG_PATH):
            messagebox.showerror("Error", "Model config not found! Run train_model_simple.py first.")
            return None
        with open(CONFIG_PATH, 'r') as f:
            return json.load(f)

    def calculate_price(self):
        if not self.model:
            return

        try:
            brand = self.brand_var.get()
            year = int(self.year_var.get())
            mileage = int(self.mileage_var.get())
            condition = self.cond_var.get()

            # Logic: Price = (Base - AgeDep - MileDep) * CondMult
            base_price = self.model['brand_values'].get(brand, 50000)
            
            age = 2026 - year
            dep_year = self.model['depreciation_per_year'] * age
            
            dep_miles = self.model['depreciation_per_km'] * mileage
            
            # Initial estimate
            estimated = base_price - dep_year - dep_miles
            
            # Apply condition
            cond_mult = self.model['condition_multipliers'].get(condition, 1.0)
            final_price = estimated * cond_mult

            # Sanity check
            final_price = max(1000, final_price) # Minimum price 1000

            self.result_var.set(f"{int(final_price):,} SAR")
            
        except Exception as e:
            messagebox.showerror("Error", f"Calculation failed: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = CarPriceApp(root)
    root.mainloop()
