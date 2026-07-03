from dataclasses import dataclass


@dataclass
class Sale:
    id: int
    product: str
    quantity: int
    price: float

    def subtotal(self) -> float:
        return self.quantity * self.price

    def is_valid(self) -> bool: #metodo de validacion
        return (
            self.product != ""
            and self.quantity > 0
            and self.price > 0
        )