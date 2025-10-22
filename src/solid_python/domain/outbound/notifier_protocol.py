from abc import ABC, abstractmethod
from src.solid_python.domain.value_objects.email import Email
from src.solid_python.domain.value_objects.phone import Phone


class NotifyByCellPhone(ABC):
    @abstractmethod
    def send_message(self, message: str, number: Phone):
        pass


class NotifyByEmail(ABC):
    @abstractmethod
    def send_message(self, message: str, email: Email):
        pass
