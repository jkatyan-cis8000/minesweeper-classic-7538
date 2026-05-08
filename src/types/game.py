from dataclasses import dataclass
from enum import Enum


class CellState(Enum):
    HIDDEN = "hidden"
    REVEALED = "revealed"
    FLAGGED = "flagged"


@dataclass
class Cell:
    state: CellState
    is_mine: bool
    adjacent_mines: int = 0


@dataclass
class Board:
    width: int
    height: int
    cells: list[list[Cell]]


class GameStatus(Enum):
    PLAYING = "playing"
    WON = "won"
    LOST = "lost"


class Difficulty(Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    EXPERT = "expert"
