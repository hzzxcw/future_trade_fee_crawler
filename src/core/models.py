from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class TradeFee(BaseModel):
    exchange: str = "SHFE"
    symbol: str
    contract: str
    fee_type: str = "日内平今仓交易手续费"
    fee_value: str
    updated_at: datetime = Field(default_factory=datetime.now)
    notice_title: str
    notice_date: str
