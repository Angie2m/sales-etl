from sales_etl.domain.entities.sale import Sale
from sales_etl.domain.ports.reader_port import ReaderPort


class ProcessSalesUseCase:

    def __init__(self, reader: ReaderPort):
        self.reader = reader

    def execute(self) -> list[Sale]:
        sales = self.reader.read()

        return sales
