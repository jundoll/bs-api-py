from __future__ import annotations

# load modules
from dataclasses import dataclass
from typing import Any


# definition class
@dataclass(frozen=True)
class DifficultyV2:
    """ScoreSaber v2の難易度情報を表すエンティティクラス。"""
    id: float | None
    difficulty: float | None
    gameMode: str | None
    rawDifficulty: str | None

    @classmethod
    def gen(cls, response: dict | None) -> DifficultyV2 | None:
        if response is not None:
            instance = cls(
                id=response.get('id'),
                difficulty=response.get('difficulty'),
                gameMode=response.get('gameMode'),
                rawDifficulty=response.get('rawDifficulty')
            )
            return instance

    @classmethod
    def gen_list(cls, response: dict | list | None) -> list[DifficultyV2 | None]:
        if response is None:
            return []
        return [cls.gen(v) for v in response]
