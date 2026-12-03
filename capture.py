"""Preserve raw punched-card observations for host interpretation."""

from collections.abc import Iterable
from dataclasses import dataclass

ROW_LABELS = ("12", "11", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9")


@dataclass(frozen=True)
class Column:
    known: int
    holes: int


def pack_card(columns: Iterable[Iterable[bool | None]], *, expected_columns: int = 80) -> tuple[Column, ...]:
    if type(expected_columns) is not int or expected_columns <= 0:
        raise ValueError("expected column count must be a positive integer")
    packed = []
    for index, column in enumerate(columns):
        if index >= expected_columns:
            raise ValueError("capture has extra columns")
        known = holes = 0
        count = 0
        for row, position in enumerate(column):
            if row >= len(ROW_LABELS):
                raise ValueError(f"column {index} has extra rows")
            if position is not None:
                if type(position) is not bool:
                    raise ValueError(f"column {index} has an invalid observation")
                known |= 1 << row
                if position:
                    holes |= 1 << row
            count += 1
        if count != len(ROW_LABELS):
            raise ValueError(f"column {index} is missing rows")
        packed.append(Column(known, holes))
    if len(packed) != expected_columns:
        raise ValueError("capture is missing columns")
    return tuple(packed)
