from enum import Enum, unique


@unique
class Timeframe(str, Enum):
    """ Period covered by the demographic metrics of account insights."""
    THIS_MONTH = "this_month"
    THIS_WEEK = "this_week"
