from datetime import datetime, timedelta, time, timezone, date

from dateutil.relativedelta import relativedelta

from src.utils.repr import beautiful_repr

MONTHS = {1: "Янв", 2: "Фев", 3: "Март", 4: "Апр", 5: "Май", 6: "Июнь",  7: "Июль", 8: "Авг", 9: "Сен", 10: "Окт", 11: "Ноя", 12: "Дек"}
WEEKDAYS = {0: 'Пн', 1: 'Вт', 2: 'Ср', 3: 'Чт', 4: 'Пт', 5: 'Сб', 6: 'Вс'}

@beautiful_repr
class Interval[T: datetime | time | date]:
    def __init__(self, start: T,
                 end: T = None,
                 duration: timedelta | relativedelta | int = None):
        self.start = start
        self.end = None
        self.duration = None

        if end:
            self._set_end(end)
            return
        if duration:
            self._set_duration(duration)
            return

        raise ValueError('end or duration param must be filled')

    def _set_end(self, end: T):
        now = dt_now()
        start = self.start
        if isinstance(self.start, time):
            start = datetime.combine(now, start)
        end = end.replace(tzinfo=start.tzinfo)
        self.end = end
        if isinstance(end, time):
            end = datetime.combine(now, end)
        self.duration = end - start

    def _set_duration(self, duration: timedelta | relativedelta | int):
        now = dt_now()
        start = self.start
        if isinstance(self.start, time):
            start = datetime.combine(now, start)

        if not isinstance(duration, (timedelta, relativedelta)):
            if isinstance(duration, int):
                duration = timedelta(minutes=duration)
            else:
                raise ValueError("Uncorrect type of duration")
        self.duration: timedelta = duration
        end = start + duration
        if not isinstance(self.start, type(start)):
            end = end.time()
        self.end = end  #.replace(tzinfo=self.start.tzinfo)

    def envelop(self, dt: T) -> bool:
        """Проверяет нахождение времени в диапазоне"""
        return self.start <= dt <= self.end

    def __eq__(self, other):
        if isinstance(other, Interval):
            return self.start == other.start and self.end == other.end
        return False

    def replace(self, start: T = None,
                end: T = None,
                duration: timedelta | int = None) -> 'Interval':
        start = start or self.start
        end = end or self.end
        duration = duration or self.duration

        return type(self)(start, end, duration)


def gen_monthrange(months_delta: int = 0) -> Interval:
    today = dt_now() + relativedelta(months=months_delta)
    start = today.replace(day=1)
    end = start + relativedelta(months=1) - timedelta(days=1)
    return Interval(start, end)


gmt_plus_3 = timezone(timedelta(hours=3))
def dt_now() -> datetime:
    dt = datetime.now(tz=gmt_plus_3)
    #dt = dt.replace(day=dt.day+1, hour=13)
    return dt
