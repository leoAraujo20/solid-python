class Product:
    def __init__(self, sku, name, price, quantity):
        self._sku = sku
        self._name = name
        self._price = price
        self._quantity = quantity

    def get_name(self):
        return self._name

    def get_quantity(self):
        return self._quantity

    def get_sku(self):
        return self._sku

    def get_price(self):
        return self._price

    def is_available(self):
        result = True if self._quantity > 0 else False
        return result
