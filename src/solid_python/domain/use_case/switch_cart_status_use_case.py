from src.solid_python.domain.outbound.repository_protocol import CartRepositoryProtocol
from src.solid_python.domain.entities.cart import CartStatus
from src.solid_python.domain.outbound.notifier_protocol import (
    NotifyByEmail,
    NotifyByCellPhone,
)
from src.solid_python.domain.value_objects.email import Email
from src.solid_python.domain.value_objects.phone import Phone


class SwitchCartStatusUseCase:
    def __init__(
        self,
        cart_repository: CartRepositoryProtocol,
        email_notifiers: list[NotifyByEmail],
        sms_notifiers: list[NotifyByCellPhone],
    ):
        self._cart_repository = cart_repository
        self._email_notifiers = email_notifiers
        self._sms_notifiers = sms_notifiers

    def execute(self, cart_id: str, new_status: CartStatus, email: Email, phone: Phone):
        cart = self._cart_repository.get(cart_id)

        cart.switch(new_status)
        message = f"O status do seu carrinho {cart_id} foi alterado para {new_status}."

        for email in self._email_notifiers:
            email.send_message(message, email)
        for sms in self._sms_notifiers:
            sms.send_message(message, phone)

        return cart
