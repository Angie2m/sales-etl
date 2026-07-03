from abc import ABC, abstractmethod

from sales_etl.domain.entities.sale import Sale

class WriterPort(ABC):

    @abstractmethod
    def write(self, sales: list[Sale]) -> None:
        pass