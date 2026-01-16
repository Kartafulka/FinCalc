from abc import abstractmethod
from datetime import date

from src.utils.date_utils import Interval
from src.utils.repr import beautiful_repr

Money = int | float
@beautiful_repr
class Tool:
    count: int = 0
    def __init__(self, name: str, duration: Interval) -> None:
        self.name = name
        self.duration = duration
    @abstractmethod
    def earn(self, month: date) -> Money: ...
    @abstractmethod
    def buy(self, amount: Money) -> Money: ...

    @abstractmethod
    def total(self) -> Money:
        ...

class CashFlow(Tool):
    def __init__(self, name: str, duration: Interval, amount: Money) -> None:
        super().__init__(name, duration)
        self.amount = amount
        self.total_amount = 0

    def earn(self, month: date) -> Money:
        if self.duration.envelop(month):
            self.total_amount += self.amount
            return self.amount
        return 0

    def buy(self, amount: Money) -> Money: return 0
    def total(self) -> Money: return 0

class Bond(Tool):
    def __init__(self, name: str, duration: Interval,
                 price: Money,
                 percent: float,
                 pay_rate: int, # раз во сколько месяцев
                 month: int, #месяц выплаты
                 count: int = 0,
                 ) -> None:
        super().__init__(name, duration)
        self.price = price
        self.percent = percent
        self.pay_rate = pay_rate
        self.month = month
        self.count = count

    def earn(self, month: date) -> Money:
        if not self.duration.envelop(month):
            return 0

        if (month.month + self.month) % self.pay_rate == 0:
            income = self.count * self.price * self.percent * self.pay_rate / 12
            return income
        return 0

    def buy(self, amount: Money) -> Money:
        new_count = int(amount // self.price)
        self.count += new_count
        return new_count * self.price

    def total(self) -> Money:
        return self.count * self.price

