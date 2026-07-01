import pandas as pd

from sales_etl.domain.entities.sale import Sale
from sales_etl.domain.ports.reader_port import ReaderPort


class CsvReader(ReaderPort):

    def read(self) -> list[Sale]:
        df = pd.read_csv("data/raw/sales.csv")

        #######Transformacion de datos a entidades
        sales = []
        for _, row in df.iterrows():
            sale = Sale(
                id=row["id"],
                product=row["product"],
                quantity=row["quantity"],
                price=row["price"],
            )  # lista
            sales.append(sale)

        return sales
