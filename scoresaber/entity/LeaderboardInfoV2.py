from __future__ import annotations

# load modules
from dataclasses import dataclass
from typing import Optional

from .Map import Map
from .DifficultyV2 import DifficultyV2
from .Realm import Realm


# definition class
@dataclass(frozen=True)
class LeaderboardInfoV2:

    id: float
    map: Optional[Map]
    difficulty: Optional[DifficultyV2]
    maxScore: float
    totalScores: float
    dailyScores: float
    createdAt: str
    realm: Optional[Realm]

    @staticmethod
    def gen(response):
        if response is not None:
            instance = LeaderboardInfoV2(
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

    @staticmethod
    def gen_list(response):
        if response is None:
            return []
        return [LeaderboardInfoV2.gen(v) for v in response]
