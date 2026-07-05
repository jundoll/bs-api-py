# load modules
from dataclasses import dataclass


# definition class
@dataclass(frozen=True)
class DifficultyV2:

    id: float
    difficulty: float
    gameMode: str
    rawDifficulty: str

    @staticmethod
    def gen(response):
        if response is not None:
            instance = DifficultyV2(
                id=response.get('id'),
                difficulty=response.get('difficulty'),
                gameMode=response.get('gameMode'),
                rawDifficulty=response.get('rawDifficulty')
            )
            return instance

    @staticmethod
    def gen_list(response):
        if response is None:
            return []
        return [DifficultyV2.gen(v) for v in response]
