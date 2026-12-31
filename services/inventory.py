from models.product import Product, PhysicalProduct, DigitalProduct


class InventoryService:
    def __init__(self, storage):
        self.storage = storage
    
    def add_product(self, product):
        products = self.storage.load_products()
        
        if any(p['sku'] == product.sku for p in products):
            raise ValueError("Product SKU already exists.")
        
        products.append({
            "sku": product.sku,
            "name": product.name,
            "price": product.price,
            "stock": product.stock,
            "type": product.__class__.__name__,
        })
        
        self.storage.save_products(products)
        
    def get_products(self):
        return self.storage.load_products()
    
    def sell_product(self, sku, quantity):
        products = self.storage.load_products()
        
        for product in products:
            if product["sku"] == sku:
                if quantity <= 0:
                    raise ValueError("Quantity must be positive.")
                
                if product["stock"] < quantity:
                    raise ValueError("Insufficient stock")
                
                product["stock"] -= quantity
                total = product["price"] * quantity
                
                self.storage.save_products(products)
                
                sale = {
                    "sku": sku,
                    "name": product["name"],
                    "quantity": quantity,
                    "total": total 
                    }
                
                self.storage.save_sale(sale)
                return sale
            
        raise ValueError("Product not found")

    def get_low_stock(self, threshold=5):
        return [
            p for p in self.get_products()
            if p["stock"] <= threshold
        ]
        
class InventoryAnalytics:
    def __init__(self, storage):
        self.storage = storage
        
    def total_revenue(self):
        sales = self.storage.load_sales()
        return sum(sale["total"] for sale in sales )
    
    def recent_sales(self, limit=5):
        return self.storage.load_sales()[-limit:]
    
    def stock_status(self):
        products = self.storage.load_products()
        return {
            "total_product": len(products),
            "total_stock": sum(p["stock"] for p in products)
        }
        
    def product_names(self):
        return[p["name"] for p in self.storage.load_products()]