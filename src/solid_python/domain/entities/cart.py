from uuid import uuid4
from typing import List, Optional
from enum import StrEnum, auto

from src.solid_python.domain.entities.product import Product

class CartStatus(StrEnum):
    ACTIVE = auto()
    FINALIZED = auto()
    EXPIRED = auto()


class Cart:
    def __init__(self, products: List[Product], cart_id: Optional[uuid4] = None):
        self._products = products
        self._cart_id = cart_id
        self._status = CartStatus.ACTIVE

    def get_cart_id(self):
        if self._cart_id is None:
            self._cart_id = uuid4()
        return self._cart_id

    def add_product(self, product: Product):
        self._products.append(product)

    def remove_product(self, product: Product):
        self._products.remove(product)

    def _cal_subtotal(self):
        prices = [
            product.get_price() for product in self._products if product.is_available()
        ]
        total = sum(prices)
        self._subtotal = total
        return total

    def get_subtotal(self):
        self._cal_subtotal()
        return self._subtotal

    def get_status(self):
        return self._status

    def switch(self, new_status):
        self._status = new_status
        return self._status


