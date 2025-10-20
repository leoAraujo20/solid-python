from src.solid_python.domain.entities.cart import Cart
from src.solid_python.domain.service.coupon.coupon_strategy import CouponStrategy


class ApplyCoupon:
    def __init__(self, coupon_strategy: CouponStrategy):
        self._coupon_strategy = coupon_strategy

    def apply(self, cart: Cart) -> float:
        subtotal = cart.get_subtotal()
        return self._coupon_strategy.apply_discount(subtotal)

    def set_coupon_strategy(self, coupon_strategy: CouponStrategy):
        self._coupon_strategy = coupon_strategy
