from abc import ABC, abstractmethod


class CouponStrategy(ABC):
    @abstractmethod
    def apply_discount(self, total_amount: float) -> float:
        pass


class BlackFridayCoupon(CouponStrategy):
    def apply_discount(self, total_amount: float) -> float:
        if total_amount < 300:
            return total_amount
        discount = total_amount * 0.20
        return total_amount - discount


class ChristmasCoupon(CouponStrategy):
    def apply_discount(self, total_amount: float) -> float:
        if total_amount < 400:
            return total_amount
        discount = total_amount * 0.25
        return total_amount - discount
