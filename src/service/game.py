from dataclasses import dataclass

from ..config.difficulty import get_difficulty_config
from ..types.game import Board, CellState, GameStatus, Difficulty
from . import board


@dataclass
class Game:
    board: Board
    status: GameStatus
    mines_remaining: int


def initialize_game(difficulty: Difficulty) -> Game:
    """Creates a new game with given difficulty."""
    config = get_difficulty_config(difficulty)
    board = create_empty_board(config["rows"], config["cols"])
    board = place_mines(board, config["mines"])
    board = calculate_adjacent_mine_counts(board)
    return Game(board=board, status=GameStatus.PLAYING, mines_remaining=config["mines"])


def reveal_cell(game: Game, row: int, col: int) -> Game:
    """Reveals a cell and processes the move."""
    if game.status != GameStatus.PLAYING:
        return game

    cell = game.board.cells[row][col]
    if cell.state == CellState.REVEALED or cell.state == CellState.FLAGGED:
        return game

    if cell.is_mine:
        cell.state = CellState.REVEALED
        return Game(
            board=game.board,
            status=GameStatus.LOST,
            mines_remaining=game.mines_remaining,
        )

    cell.state = CellState.REVEALED

    if cell.adjacent_mines == 0:
        game = _flood_reveal(game, row, col)

    if _check_win(game):
        return Game(
            board=game.board,
            status=GameStatus.WON,
            mines_remaining=game.mines_remaining,
        )

    return game


def _flood_reveal(game: Game, row: int, col: int) -> Game:
    stack = [(row, col)]
    while stack:
        r, c = stack.pop()
        neighbors = board.get_neighbors(r, c, game.board.width, game.board.height)
        for nr, nc in neighbors:
            neighbor_cell = game.board.cells[nr][nc]
            if neighbor_cell.state == CellState.HIDDEN and not neighbor_cell.is_mine:
                neighbor_cell.state = CellState.REVEALED
                if neighbor_cell.adjacent_mines == 0:
                    stack.append((nr, nc))
    return game


def _check_win(game: Game) -> bool:
    for r in range(game.board.height):
        for c in range(game.board.width):
            cell = game.board.cells[r][c]
            if not cell.is_mine and cell.state != CellState.REVEALED:
                return False
    return True


def flag_cell(game: Game, row: int, col: int) -> Game:
    """Toggles a flag on a cell."""
    if game.status != GameStatus.PLAYING:
        return game

    cell = game.board.cells[row][col]
    if cell.state == CellState.HIDDEN:
        cell.state = CellState.FLAGGED
        game.mines_remaining -= 1
    elif cell.state == CellState.FLAGGED:
        cell.state = CellState.HIDDEN
        game.mines_remaining += 1

    return game


def check_win(game: Game) -> bool:
    """Checks if the game is won."""
    return game.status == GameStatus.WON


def check_loss(game: Game) -> bool:
    """Checks if the game is lost."""
    return game.status == GameStatus.LOST
