from typing import Optional

from ..types.game import Board, Cell, CellState


def create_empty_board(rows: int, cols: int) -> Board:
    """Creates empty board with hidden cells."""
    cells = [
        [Cell(state=CellState.HIDDEN, is_mine=False, adjacent_mines=0) for _ in range(cols)]
        for _ in range(rows)
    ]
    return Board(width=cols, height=rows, cells=cells)


def get_neighbors(row: int, col: int, width: int, height: int) -> list[tuple[int, int]]:
    """Returns all valid neighbor coordinates for a cell at (row, col)."""
    neighbors = []
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if dr == 0 and dc == 0:
                continue
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < height and 0 <= new_col < width:
                neighbors.append((new_row, new_col))
    return neighbors


def place_mines(board: Board, num_mines: int, safe_row: Optional[int] = None, safe_col: Optional[int] = None) -> Board:
    """Places mines on the board randomly, ensuring first click is safe if coordinates provided."""
    from ..providers.random import shuffle

    cells_to_mine = []
    for r in range(board.height):
        for c in range(board.width):
            if safe_row is not None and safe_col is not None:
                neighbors = get_neighbors(safe_row, safe_col, board.width, board.height)
                if (r == safe_row and c == safe_col) or (r, c) in neighbors:
                    continue
            cells_to_mine.append((r, c))

    shuffle(cells_to_mine)
    mines_to_place = cells_to_mine[:num_mines]

    for r, c in mines_to_place:
        board.cells[r][c].is_mine = True

    return board


def calculate_adjacent_mine_counts(board: Board) -> Board:
    """Computes mine counts for all cells."""
    for r in range(board.height):
        for c in range(board.width):
            if board.cells[r][c].is_mine:
                continue
            neighbors = get_neighbors(r, c, board.width, board.height)
            count = sum(1 for nr, nc in neighbors if board.cells[nr][nc].is_mine)
            board.cells[r][c].adjacent_mines = count
    return board
