from ..types.game import Difficulty


BEGINNER_CONFIG = {"rows": 9, "cols": 9, "mines": 10}
INTERMEDIATE_CONFIG = {"rows": 16, "cols": 16, "mines": 40}
EXPERT_CONFIG = {"rows": 16, "cols": 30, "mines": 99}


def get_difficulty_config(difficulty: Difficulty) -> dict:
    """Returns config with rows, cols, mine_count for the given difficulty."""
    configs = {
        Difficulty.BEGINNER: BEGINNER_CONFIG,
        Difficulty.INTERMEDIATE: INTERMEDIATE_CONFIG,
        Difficulty.EXPERT: EXPERT_CONFIG,
    }
    return configs[difficulty]
