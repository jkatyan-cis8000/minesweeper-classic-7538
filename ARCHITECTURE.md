# ARCHITECTURE.md

Written by team-lead before spawning teammates. This is the shared blueprint —
teammates read it to understand what they are building and how their module fits.

## Module Structure

- `src/types/game.py`: Core types for Minesweeper - CellState (hidden, revealed, flagged), Cell (position, state, mine_indicator), Board (2D grid), GameStatus (playing, won, lost), Difficulty (beginner, intermediate, expert)
- `src/config/difficulty.py`: Difficulty level configurations - beginner (9x9, 10 mines), intermediate (16x16, 40 mines), expert (16x30, 99 mines)
- `src/service/board.py`: Board generation logic - create_empty_board, place_mines_randomly, calculate_adjacent_mine_counts
- `src/service/game.py`: Game state management - initialize_game, reveal_cell, toggle_flag, check_game_status, is_won
- `src/ui/cli.py`: CLI user interface - render_board, parse_user_input, main game loop
- `src/utils/grid.py`: Grid utilities - get_neighbors, is_valid_position

## Interfaces

### types/game.py
- `CellState` enum: HIDDEN, REVEALED, FLAGGED
- `Cell` dataclass: row, col, state, is_mine, adjacent_count
- `Board` dataclass: rows, cols, cells (2D list)
- `GameStatus` enum: PLAYING, WON, LOST
- `Difficulty` enum: BEGINNER, INTERMEDIATE, EXPERT

### config/difficulty.py
- `get_difficulty_config(difficulty: Difficulty) -> dict`: Returns config with rows, cols, mine_count
- Constants: BEGINNER_CONFIG, INTERMEDIATE_CONFIG, EXPERT_CONFIG

### service/board.py
- `create_empty_board(rows: int, cols: int) -> Board`: Creates empty board with hidden cells
- `place_mines_randomly(board: Board, mine_count: int, safe_row: int, safe_col: int) -> Board`: Places mines ensuring first click is safe
- `calculate_adjacent_mine_counts(board: Board) -> Board`: Computes mine counts for all cells

### service/game.py
- `initialize_game(difficulty: Difficulty) -> dict`: Creates new game with board, mine positions, status
- `reveal_cell(game: dict, row: int, col: int) -> tuple[GameStatus, bool]`: Reveals cell, returns status and whether mine hit
- `toggle_flag(game: dict, row: int, col: int) -> None`: Toggles flag state on cell
- `check_game_status(game: dict) -> GameStatus`: Checks if game is won/lost
- `is_won(game: dict) -> bool`: True if all non-mine cells revealed

### ui/cli.py
- `render_board(board: Board, show_mines: bool = False) -> str`: Renders board as ASCII grid
- `parse_user_input(input_str: str) -> tuple[str, int, int] | None`: Parses "r 1 2" or "f 1 2" format
- `main_game_loop(difficulty: Difficulty) -> None`: Main game loop with input, render, status check

### utils/grid.py
- `get_neighbors(board: Board, row: int, col: int) -> list[tuple[int, int]]`: Returns valid neighbor positions
- `is_valid_position(board: Board, row: int, col: int) -> bool`: Checks if position is within bounds

## Shared Data Structures

### Cell
```python
@dataclass
class Cell:
    row: int
    col: int
    state: CellState
    is_mine: bool
    adjacent_count: int = 0
```

### Board
```python
@dataclass
class Board:
    rows: int
    cols: int
    cells: list[list[Cell]]
```

### Game State
```python
{
    "board": Board,
    "mine_positions": set[tuple[int, int]],
    "status": GameStatus,
    "flags_placed": int,
    "cells_revealed": int
}
```

## External Dependencies

- No external dependencies required (pure Python standard library)
