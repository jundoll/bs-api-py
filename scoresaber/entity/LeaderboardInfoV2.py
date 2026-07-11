from __future__ import annotations

# load modules
from dataclasses import dataclass

from .Map import Map
from .DifficultyV2 import DifficultyV2
from .Realm import Realm


# definition class
@dataclass(frozen=True)
class LeaderboardInfoV2:
    """ScoreSaber v2のリーダーボード情報を表すエンティティクラス。"""
    id: float | None
    map: Map | None
    difficulty: DifficultyV2 | None
    maxScore: float | None
    totalScores: float | None
    dailyScores: float | None
    createdAt: str | None
    realm: Realm | None

    @classmethod
    def gen(cls, response: dict | None) -> LeaderboardInfoV2 | None:
        if response is not None:
            instance = cls(
                id=response.get('id'),
                map=Map.gen(response.get('map')),
                difficulty=DifficultyV2.gen(response.get('difficulty')),
                maxScore=response.get('maxScore'),
                totalScores=response.get('totalScores'),
                dailyScores=response.get('dailyScores'),
                createdAt=response.get('createdAt'),
                realm=Realm.gen(response.get('realm'))
            )
            return instance

    @classmethod
    def gen_list(cls, response: dict | list | None) -> list[LeaderboardInfoV2 | None]:
        if response is None:
            return []
        return [cls.gen(v) for v in response]
