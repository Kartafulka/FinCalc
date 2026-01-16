import copy
from datetime import date

from dateutil.relativedelta import relativedelta

from src.core.tool.main import Tool, Money
from src.utils.date_utils import Interval


class Calculator:
    _tools: list[tuple[Tool, Interval]]
    _duration: Interval # Длительность симуляции

    _free:  Money


    def __init__(self,
                 duration: Interval,
                 start_capital: Money,
                 tools: list[tuple[Tool, Interval]] | None,
                 inflation: float):
        self._duration = duration
        self._free = start_capital
        self._tools = tools
        self._inflation = inflation

        self.stats = {}
    def add_tool(self, tool: Tool, duration: Interval):
        self._tools.append((tool, duration))


    def calc(self) -> None: #считает весь период своего существования
        month = self._duration.start
        while self._duration.envelop(month):
            self._freeze_stats(month)
            self.calc_month(month)

            month += relativedelta(months=1)
        self._freeze_stats(month)


    def calc_month(self, month: date):
        self._earn(month)
        self._buy(month)

    def _earn(self, month: date):
        for tool, duration in self._tools:
            if not duration.envelop(month):
                continue
            self._free += tool.earn(month)


    def _buy(self, month: date):
        for tool, duration in self._tools:
            if not duration.envelop(month):
                continue
            self._free -= tool.buy(self._free)

    def _get_total_in_tools(self) -> Money:
        return sum(tool.total() for tool, _ in self._tools)

    def _freeze_stats(self, month: date):
        self.stats[month] = {
            'total': self._get_total_in_tools()+self._free,
            'tools': [copy.copy(tool) for tool, dur in self._tools]
        }
