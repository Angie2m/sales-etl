from sales_etl.application.use_cases.process_sales_use_case import ProcessSalesUseCase
from sales_etl.infrastructure.readers.csv_reader import CsvReader
from sales_etl.infrastructure.writers.csv_writer import CsvWriter


def main():
    print("Entré a main")

    reader = CsvReader()
    writer = CsvWriter()

    process_sales = ProcessSalesUseCase(
        reader,
        writer,
    )

    sales = process_sales.execute()

    for sale in sales:
        print(sale)


if __name__ == "__main__":
    main()