from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class FilterState:
    eqp: str
    handler: str
    zone: str
    slot: str
    model: str
    date: str
    date_from: str
    date_to: str
    scraps: Tuple[str, ...]