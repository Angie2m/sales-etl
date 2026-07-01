from sales_etl.application.use_cases.process_sales_use_case import (
    ProcessSalesUseCase,
)
from sales_etl.infrastructure.readers.csv_reader import CsvReader


def main():
    reader = CsvReader()

    process_sales = ProcessSalesUseCase(reader)

    sales = process_sales.execute()

    for sale in sales:
        print(sale)
        print(f"Subtotal: {sale.subtotal()}")


if __name__ == "__main__":
    main()
