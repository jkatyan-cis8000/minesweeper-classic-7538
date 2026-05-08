# Types Layer Design

## Overview

The `types` layer contains pure type definitions for the Minesweeper domain. This layer has no logic, only type definitions, dataclasses, and enums.

## Modules

### game.py

Core types for Minesweeper:

- **CellState** (Enum): Represents the state of a cell
  - `HIDDEN`: Cell is covered
  - `REVEALED`: Cell is uncovered
  - `FLAGGED`: Cell is marked as a mine

- **Cell** (dataclass): Represents a single cell on the board
  - `state`: CellState - current state of the cell
  - `is_mine`: bool - whether this cell contains a mine
  - `adjacent_mines`: int = 0 - count of neighboring mines

- **Board** (dataclass): Represents the game board
  - `width`: int - number of columns
  - `height`: int - number of rows
  - `cells`: list[list[Cell]] - 2D grid of cells

- **GameStatus** (Enum): Represents the game state
  - `PLAYING`: Game is in progress
  - `WON`: Game has been won
  - `LOST`: Game has been lost

- **Difficulty** (Enum): Represents game difficulty levels
  - `BEGINNER`: 9x9 grid, 10 mines
  - `INTERMEDIATE`: 16x16 grid, 40 mines
  - `EXPERT`: 16x30 grid, 99 mines

## Architecture

This layer follows the "types as boundaries" pattern. All other layers import from `types` to use these definitions. The layer has no imports of other layers (only standard library imports like `dataclasses` and `enum`).

## Compliance

- No external dependencies
- No business logic
- No side effects
- Pure type definitions only
