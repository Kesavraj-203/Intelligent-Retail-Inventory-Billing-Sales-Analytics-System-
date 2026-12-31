import json
import os


class StorageManager:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        os.makedirs(self.data_dir, exist_ok=True)
        
        self.products_file = os.path.join(data_dir, "products.json")
        self.sales_file = os.path.join(data_dir, "sales.jsonl")
        
    def load_products(self):
        try:
            with open(self.products_file, "r") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []
        
    def save_products(self, products):
        with open(self.products_file, "w") as f:
            json.dump(products, f, indent=4)
            
    def save_sale(self, sale):
        with open(self.sales_file, "a") as f:
            f.write(json.dumps(sale) + "\n")
            
    def load_sales(self):
        sales = []
        try:
            with open(self.sales_file, "r") as f:
                for line in f:
                    if line.strip():
                        sales.append(json.loads(line))
        except FileNotFoundError:
            pass
        return sales
    