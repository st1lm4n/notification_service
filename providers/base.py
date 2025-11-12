from abc import ABC, abstractmethod

class NotificationProvider(ABC):
    @abstractmethod
    def send(self, recipient: str, message: str) -> bool:
        pass

    @property
    @abstractmethod
    def name(self) -> str:
        pass