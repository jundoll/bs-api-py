# load modules
from dataclasses import dataclass


# definition class
@dataclass(frozen=True)
class DifficultyV2:

    id: float
    difficulty: float
    gameMode: str
    rawDifficulty: str


# definition function
def gen(response):

    if response is not None:
        instance = DifficultyV2(
            id=response.get('id'),
            difficulty=response.get('difficulty'),
            gameMode=response.get('gameMode'),
            rawDifficulty=response.get('rawDifficulty')
        )
        return instance


def gen_list(response):
    if response is None:
        return []
    return [gen(v) for v in response]
