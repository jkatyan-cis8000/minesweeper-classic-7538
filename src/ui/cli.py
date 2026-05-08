from ..config.difficulty import get_difficulty_config
from ..types.game import CellState, Difficulty, GameStatus
from ..service.game import Game, initialize_game, reveal_cell, flag_cell, check_win, check_loss


def render_board(game: Game) -> str:
    """Renders the game board as ASCII string."""
    lines = []
    board = game.board
    
    header = "   " + " ".join(f"{c:2d}" for c in range(board.width))
    lines.append(header)
    lines.append("  +" + "--" * board.width + "+")
    
    for r in range(board.height):
        row_str = f"{r:2d}|"
        for c in range(board.width):
            cell = board.cells[r][c]
            if cell.state == CellState.HIDDEN:
                row_str += " ❖"
            elif cell.state == CellState.FLAGGED:
                row_str += " 🚩"
            elif cell.state == CellState.REVEALED:
                if cell.is_mine:
                    row_str += " ☠"
                elif cell.adjacent_mines == 0:
                    row_str += "  "
                else:
                    row_str += f" {cell.adjacent_mines}"
        row_str += " |"
        lines.append(row_str)
    
    lines.append("  +" + "--" * board.width + "+")
    lines.append(f"Mines remaining: {game.mines_remaining}")
    
    return "\n".join(lines)


def parse_input(line: str) -> tuple[str, int, int] | None:
    """Parses user input. Returns (action, row, col) or None if invalid."""
    parts = line.strip().split()
    if len(parts) != 3:
        return None
    
    action = parts[0].lower()
    try:
        row = int(parts[1])
        col = int(parts[2])
        return (action, row, col)
    except ValueError:
        return None


def select_difficulty() -> Difficulty:
    """Prompts user to select difficulty."""
    print("Select difficulty:")
    print("1. Beginner (9x9, 10 mines)")
    print("2. Intermediate (16x16, 40 mines)")
    print("3. Expert (16x30, 99 mines)")
    
    while True:
        choice = input("Enter choice (1-3): ").strip()
        if choice == "1":
            return Difficulty.BEGINNER
        elif choice == "2":
            return Difficulty.INTERMEDIATE
        elif choice == "3":
            return Difficulty.EXPERT
        print("Invalid choice. Please enter 1, 2, or 3.")


def play_game() -> None:
    """Main game loop."""
    difficulty = select_difficulty()
    config = get_difficulty_config(difficulty)
    
    game = initialize_game(difficulty)
    
    print("\nNew game started!")
    print(f"Board: {config['rows']}x{config['cols']}, Mines: {config['mines']}")
    print("\nCommands: 'r row col' to reveal, 'f row col' to flag, 'q' to quit")
    
    while game.status == GameStatus.PLAYING:
        print("\n" + render_board(game))
        
        line = input("\nEnter command: ").strip()
        
        if line.lower() == "q":
            print("Game quit.")
            return
        
        parsed = parse_input(line)
        if parsed is None:
            print("Invalid input. Use 'r row col' or 'f row col'.")
            continue
        
        action, row, col = parsed
        
        if not (0 <= row < config["rows"] and 0 <= col < config["cols"]):
            print(f"Invalid position. Row: 0-{config['rows']-1}, Col: 0-{config['cols']-1}")
            continue
        
        if action == "r":
            game = reveal_cell(game, row, col)
        elif action == "f":
            game = flag_cell(game, row, col)
        else:
            print("Unknown action. Use 'r' to reveal or 'f' to flag.")
            continue
        
        if check_win(game):
            print("\n" + render_board(game))
            print("\n🎉 You won!")
            return
        elif check_loss(game):
            print("\n" + render_board(game))
            print("\n💥 You lost!")
            return
    
    if game.status == GameStatus.WON:
        print("\n🎉 You won!")
    elif game.status == GameStatus.LOST:
        print("\n💥 You lost!")


def main() -> None:
    """Entry point for CLI game."""
    while True:
        play_game()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            break
    print("Goodbye!")


if __name__ == "__main__":
    main()
