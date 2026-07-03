from sales_etl.application.transformers.sales_transformer import SalesTransformer
from sales_etl.domain.entities.sale import Sale
from sales_etl.domain.ports.reader_port import ReaderPort
from sales_etl.domain.ports.writer_port import WriterPort


class ProcessSalesUseCase:

    def __init__(
        self,
        reader: ReaderPort,
        writer: WriterPort,
    ):
        self.reader = reader
        self.writer = writer
        self.transformer = SalesTransformer()

    def execute(self) -> list[Sale]:

        sales = self.reader.read()

        sales = self.transformer.transform(sales)

        self.writer.write(sales)

        return sales