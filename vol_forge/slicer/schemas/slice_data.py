# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import pandera.polars as pa


class OptionSliceSchema(pa.DataFrameModel):
    symbol: str
    strike: float
    right: str
    close: float = pa.Field(nullable=True)
    volume: int
    bid_size: int
    bid: float
    ask_size: int
    ask: float
    mid: float
    bid_ask_spread: float
