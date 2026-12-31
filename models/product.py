class Product:
    def __init__(self, sku, name, price, stock):
        self.sku = sku
        self.name = name
        self.price = price
        self.stock = stock
        
    def get_details(self):
        return (
            f"product ID: {self.sku}\n"
            f"product Name: {self.name}\n"
            f"price: {self.price:.2f}\n"
            f"stock: {self.stock}"
        )
        
        
class PhysicalProduct(Product):
    def __init__(self, sku, name, price, stock, weight):
        super().__init__(sku, name, price, stock)
        self.weight = weight
        
    def get_details(self):
        return (
            super().get_details() + f"\nweight: {self.weight} kg"
        )
        
        
class DigitalProduct(Product):
    def get_details(self):
        return super().get_details() + "\nType: Digital Product"
    