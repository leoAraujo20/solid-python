from src.solid_python.domain.entities.cart import Cart
from src.solid_python.domain.outbound.repository_protocol import (
    CreateRepository,
    DeleteRepository,
    GetRepository,
    UpdateRepository,
)

ARRAY_CARTS: list[Cart] = []

class CartRepository(
    GetRepository, UpdateRepository, DeleteRepository, CreateRepository
):
    def get(self, repo_id: str):
        for cart in ARRAY_CARTS:
            if cart.get_cart_id() == repo_id:
                return cart
        return None
    
    def delete(self, repo_id):
        for i, cart in enumerate(ARRAY_CARTS):
            if cart.get_cart_id() == repo_id:
                del ARRAY_CARTS[i]
                return True

    def update(self, repo_id: str, data: Cart):
        for i, cart in enumerate(ARRAY_CARTS):
            if cart.get_cart_id() == repo_id:
                ARRAY_CARTS[i] = data
                return cart
        return None

    def create(self, data: Cart):
        ARRAY_CARTS.append(data)
        return data