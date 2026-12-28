from abc import ABC, abstractmethod
from typing import Any

class AnalyticsInterface(ABC):
    @abstractmethod
    def run(self, input_data: Any) -> Any:
        pass

class HumanAnalyticsInterface(AnalyticsInterface):
    pass

class VehicleAnalyticsInterface(AnalyticsInterface):
    pass

class IdentityInterface(AnalyticsInterface):
    pass

class IntrusionInterface(AnalyticsInterface):
    pass

class ValidationInterface(AnalyticsInterface):
    pass

class CorrelationInterface(AnalyticsInterface):
    pass

class EventTransport(ABC):
    @abstractmethod
    def publish(self, topic: str, message: Any) -> None:
        pass

    @abstractmethod
    def subscribe(self, topic: str, handler: Any) -> None:
        pass

class OrchestratorInterface(ABC):
    pass

class EvidenceStoreInterface(ABC):
    @abstractmethod
    def store(self, key: str, data: bytes) -> None:
        pass
