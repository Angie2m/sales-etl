from sales_etl.domain.entities.sale import Sale


class SalesTransformer:

    def transform(self, sales: list[Sale]) -> list[Sale]:

        valid_sales = []

        for sale in sales:

            product = (
                sale.product.strip()
                if isinstance(sale.product, str)
                else ""
            )

            new_sale = Sale(
                id=sale.id,
                product=product,
                quantity=sale.quantity,
                price=sale.price,
            )

            if new_sale.is_valid():
                valid_sales.append(new_sale)

        return valid_sales