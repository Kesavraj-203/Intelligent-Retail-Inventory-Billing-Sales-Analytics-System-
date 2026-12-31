
class RetailError(Exception):
    pass

class InvalidproductError(RetailError):
    pass

class ProductNotFoundError(RetailError):
    pass


class InsufficientStockError(RetailError):
    pass