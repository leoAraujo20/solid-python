from enum import Enum, auto

from solid_python.domain.service.coupon.coupon_strategy import (
    BlackFridayCoupon,
    ChristmasCoupon,
    CouponStrategy,
)


class TypeCoupon(Enum):
    BLACK_FRIDAY = auto()
    CHRISTMAS = auto()


class StrategyCouponFactory:
    _strategies = {
        TypeCoupon.BLACK_FRIDAY: BlackFridayCoupon(),
        TypeCoupon.CHRISTMAS: ChristmasCoupon(),
    }

    @classmethod
    def get_strategy(cls, strategy_type: TypeCoupon) -> CouponStrategy:
        try:
            return cls._strategies[strategy_type]
        except KeyError:
            raise ValueError(f"Strategy {strategy_type} não encontrada.")
