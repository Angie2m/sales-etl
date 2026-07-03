import pandas as pd

from sales_etl.domain.entities.sale import Sale
from sales_etl.domain.ports.writer_port import WriterPort


class CsvWriter(WriterPort):

    def write(self, sales: list[Sale]) -> None:

        data = []

        for sale in sales:
            data.append(
                {   #Convertimos cada objeto en un diccionario
                    "id": sale.id,
                    "product": sale.product,
                    "quantity": sale.quantity,
                    "price": sale.price,
                    "subtotal": sale.subtotal(),
                }
            )

        df = pd.DataFrame(data)#Creamos el DataFrame

        df.to_csv("data/processed/sales_clean.csv", index=False) #Guardamos el archivo