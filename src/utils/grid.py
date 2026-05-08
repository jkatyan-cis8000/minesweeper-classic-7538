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


def is_valid_position(row: int, col: int, width: int, height: int) -> bool:
    """Checks if position (row, col) is within board bounds."""
    return 0 <= row < height and 0 <= col < width
