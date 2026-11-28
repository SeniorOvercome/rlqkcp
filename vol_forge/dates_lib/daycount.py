# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from datetime import date


def get_daycount(*, start_date: date, end_date: date) -> float:
    ttm = (end_date - start_date).days / 365
    return ttm
