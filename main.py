from __future__ import annotations
from typing import Tuple

class CoffeeOrder:
    def __init__(
        self,
        base: str,
        size: str,
        milk: str = "none",
        syrups: Tuple[str, ...] = (),
        sugar: int = 0,
        iced: bool = False,
        price: float = 0.0,
    ):
        self.base: str = base
        self.size: str = size
        self.milk: str = milk
        self.syrups: Tuple[str, ...] = syrups
        self.sugar: int = sugar
        self.iced: bool = iced
        self.price: float = price
        parts = [f"{size} {base}"]
        if milk != "none":
            parts.append(f"with {milk} milk")
        if syrups:
            parts.append("+ " + ", ".join(syrups))
        if iced:
            parts.append("(iced)")
        if sugar > 0:
            parts.append(f"{sugar} tsp sugar")
        self.description: str = " ".join(parts)

    def __str__(self) -> str:
        return f"{self.description} | {self.price:.2f} ₽" if self.description else f"{self.price:.2f} ₽"

class CoffeeOrderBuilder:
    BASE_PRICES = {"espresso": 200, "americano": 250, "latte": 300, "cappuccino": 320}
    SIZE_MULTIPLIER = {"small": 1.0, "medium": 1.2, "large": 1.4}
    MILK_PRICE = {"none": 0.0, "whole": 30, "skim": 30, "oat": 60, "soy": 50}
    SYRUP_PRICE = 40
    ICED_PRICE = 0.2
    MAX_SYRUPS = 4
    MAX_SUGAR = 5

    def __init__(self) -> None:
        self.clear_all()

    def clear_all(self) -> None:
        self._base: str | None = None
        self._size: str | None = None
        self._milk: str = "none"
        self._syrups: list[str] = []
        self._sugar: int = 0
        self._iced: bool = False

    def set_base(self, base: str) -> CoffeeOrderBuilder:
        if base not in self.BASE_PRICES:
            raise ValueError(f"Недопустимая база: {base}")
        self._base = base
        return self

    def set_size(self, size: str) -> CoffeeOrderBuilder:
        if size not in self.SIZE_MULTIPLIER:
            raise ValueError(f"Недопустимый размер: {size}")
        self._size = size
        return self

    def set_milk(self, milk: str) -> CoffeeOrderBuilder:
        if milk not in self.MILK_PRICE:
            raise ValueError(f"Недопустимое молоко: {milk}")
        self._milk = milk
        return self

    def add_syrup(self, name: str) -> CoffeeOrderBuilder:
        if name not in self._syrups and len(self._syrups) < self.MAX_SYRUPS:
            self._syrups.append(name)
        return self

    def set_sugar(self, teaspoons: int) -> CoffeeOrderBuilder:
        if not (0 <= teaspoons <= self.MAX_SUGAR):
            raise ValueError(f"Сахар должен быть в диапазоне 0..{self.MAX_SUGAR}")
        self._sugar = teaspoons
        return self

    def set_iced(self, iced: bool = True) -> CoffeeOrderBuilder:
        self._iced = iced
        return self

    def clear_extras(self) -> CoffeeOrderBuilder:
        self._milk = "none"
        self._syrups = []
        self._sugar = 0
        self._iced = False
        return self

    def build(self) -> CoffeeOrder:
        if self._base is None:
            raise ValueError("Обязательное поле base не задано")
        if self._size is None:
            raise ValueError("Обязательное поле size не задано")
        price = self.BASE_PRICES[self._base] * self.SIZE_MULTIPLIER[self._size]
        price += self.MILK_PRICE[self._milk]
        price += self.SYRUP_PRICE * len(self._syrups)
        if self._iced:
            price += self.ICED_PRICE
        return CoffeeOrder(
            base=self._base,
            size=self._size,
            milk=self._milk,
            syrups=tuple(self._syrups),
            sugar=self._sugar,
            iced=self._iced,
            price=price
        )

if __name__ == "__main__":
    builder = CoffeeOrderBuilder()

    order1 = (
        builder
        .set_base("latte")
        .set_size("medium")
        .set_milk("oat")
        .add_syrup("vanilla")
        .add_syrup("caramel")
        .set_sugar(2)
        .set_iced()
        .build()
    )
    assert isinstance(order1, CoffeeOrder)
    assert order1.price > 0
    assert "oat" in order1.description
    assert len(order1.syrups) == 2
    print(order1)

    builder.clear_extras()
    order2 = builder.set_base("espresso").set_size("small").set_sugar(1).build()
    assert order1.base == "latte"
    assert order2.base == "espresso"
    print(order2)

    try:
        builder.clear_extras().set_size("medium").build()
    except ValueError as e:
        print("Проверка base:", e)

    try:
        builder.clear_extras().set_base("americano").build()
    except ValueError as e:
        print("Проверка size:", e)

    try:
        builder.clear_extras().set_base("cappuccino").set_size("large").set_sugar(10).build()
    except ValueError as e:
        print("Сахар > 5:", e)

    order3 = builder.clear_extras().set_base("latte").set_size("medium").add_syrup("vanilla").add_syrup("vanilla").build()
    assert len(order3.syrups) == 1

    order4 = builder.clear_extras().set_base("latte").set_size("medium").set_iced().build()
    assert order4.iced is True
    print(order4)