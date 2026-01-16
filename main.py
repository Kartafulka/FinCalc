from datetime import date
from pprint import pprint

from dateutil.relativedelta import relativedelta

from src.core.calc.main import Calculator
from src.core.tool.main import CashFlow, Bond
from src.utils.date_utils import Interval

start_date = date(2025, 1, 1)

max_interval = Interval(start=start_date, duration=relativedelta(years=2))

income_flow = CashFlow("С ЗП", max_interval, 1400)
cool_bond = Bond("Крутая штука", max_interval, 200, 0.18, 3, 3)

calc = Calculator(
    duration=max_interval,
    start_capital=11000,
    tools=[
        (income_flow, max_interval),
        (cool_bond, max_interval)
    ],
    inflation=0.15
)

calc.calc()

pprint([(k, v) for k, v in calc.stats.items()])


def filter_tools(tools, tupe):
    return list(filter(lambda tool: isinstance(tool, tupe), tools))[0]

months = list(calc.stats.values())
first_month = months.pop(0)
last_month = months.pop(-1)

start = first_month['total']
total = last_month['total']

cf = filter_tools(last_month['tools'], CashFlow)
bonds = filter_tools(last_month['tools'], Bond)

abs_start = start + cf.total_amount

print("")
print('Итого денег: ', total)
print('Куплено облигаций', bonds.count)
print(f'Итоговый доход {total - abs_start}р ({(total / abs_start - 1) * 100:.2f}%)')
print()
print(f'Доход от начального капитала {start}р  ({(total / start) * 100:.2f}%)')
print(f'Доля периодических вложений {cf.total_amount}р ({(cf.total_amount / start) * 100:.2f}%)')


old = False
if old:
    # начальные значения
    start = 11000

    start_time = 12 * 2

    # пополнение бюджета
    add = 1400
    add_time = start_time

    # инфа по облигации
    price = 200
    per = 0.18
    pay_rate = 6

    add_time = start_time - add_time
    time = start_time
    total = start
    c = 0
    while time >= 0:
        print('месяцев до конца', time)
        print(f'баланс {total}р')

        buy = int(total // price)
        if buy != 0:
            print(f'куплено {buy}шт')
            c += buy
            total -= buy * price

        if time > add_time:
            total += add
            print(f'пополнено {add}р')
        if time % pay_rate == 0:
            a = c * price * per * pay_rate / 12
            print(f"в месяц {a}р за {c} обл.")
        else:
            a = 0

        total += a
        print()

        time -= 1

    add_time = start_time - add_time

    total += c * price
    abs_start = start + add * add_time
    print()
    print('Итого денег: ', total)
    print('Куплено облигаций', c)
    print(f'Итоговый доход {total - abs_start}р ({(total / abs_start - 1) * 100:.2f}%)')
    print()
    print(f'Доход от начального капитала {start}р  ({(total / start) * 100:.2f}%)')
    print(f'Доля периодических вложений {add * add_time}р ({((add * add_time) / start) * 100:.2f}%)')