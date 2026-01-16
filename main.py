# начальные значения
start = 11000

start_time = 60 + 12

# пополнение бюджета
add = 1400
add_time = start_time

# инфа по облигации
price = 200
per = 0.18
pay_rate = 1

add_time = start_time - add_time
time = start_time
total = start
c = 0


def calc():
    global total, c

    buy = int(total // price)
    if buy != 0:
        print(f'куплено {buy}шт')
        c += buy
        total -= buy * price

    if (time % pay_rate == 0) \
            and (time != start_time):
        return c * price * per * pay_rate / 12
    return 0


while time >= 0:
    print('месяцев до конца', time)
    print(f'баланс {total}р')
    a = calc()
    if a != 0:
        print(f"в месяц {a}р за {c} обл.")
    total += a
    if time > add_time:
        total += add
        print(f'пополнено {add}р')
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