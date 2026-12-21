from enum import Enum, unique


@unique
class MetricType(str, Enum):
    """ Designates how the results of account insights are aggregated."""
    TIME_SERIES = "time_series"
    TOTAL_VALUE = "total_value"
