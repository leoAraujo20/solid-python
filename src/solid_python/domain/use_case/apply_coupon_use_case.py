from src.solid_python.domain.entities.cart import Cart
from src.solid_python.domain.factories.coupon_strategy_factory import (
    TypeCoupon,
    StrategyCouponFactory,
)
from src.solid_python.domain.service.coupon.apply_coupon import ApplyCoupon


class ApplyCouponUseCase:
    @classmethod
    def execute(cls, cart: Cart, coupon: TypeCoupon) -> dict:
        subtotal = cart.get_subtotal()
        strategy = StrategyCouponFactory.get_strategy(coupon)
        apply_coupon_service = ApplyCoupon(strategy)
        new_subtotal = apply_coupon_service.apply(cart)

        return {
            "subtotal": subtotal,
            "new_subtotal": new_subtotal,
            "applied_coupon": coupon
        }

