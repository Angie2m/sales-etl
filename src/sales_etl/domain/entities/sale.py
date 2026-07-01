from dataclasses import dataclass


@dataclass
class Sale:
    id: int
    product: str
    quantity: int
    price: float

    def subtotal(self) -> float:
        return self.quantity * self.price
