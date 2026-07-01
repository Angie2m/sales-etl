from abc import ABC, abstractmethod  # Abstract Base Class
from sales_etl.domain.entities.sale import Sale


class ReaderPort(ABC):
    @abstractmethod
    def read(
        self,
    ) -> list[
        Sale
    ]:  # cualquier clase que herede de ReaderPort debe implementar el metodo read, devolvera una lista de objetos Sale.
        pass
