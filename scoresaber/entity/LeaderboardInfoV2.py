from __future__ import annotations

# load modules
from dataclasses import dataclass
from typing import Optional

from . import Map, DifficultyV2, Realm


# definition class
@dataclass(frozen=True)
class LeaderboardInfoV2:

    id: float
    map: Optional[Map.Map]
    difficulty: Optional[DifficultyV2.DifficultyV2]
    maxScore: float
    legacyMaxScore: Optional[float]
    totalScores: float
    dailyScores: float
    createdAt: str
    realm: Optional[Realm.Realm]


# definition function
def gen(response):

    if response is not None:
        instance = LeaderboardInfoV2(
            id=response.get('id'),
            map=Map.gen(response.get('map')),
            difficulty=DifficultyV2.gen(response.get('difficulty')),
            maxScore=response.get('maxScore'),
            legacyMaxScore=response.get('legacyMaxScore'),
            totalScores=response.get('totalScores'),
            dailyScores=response.get('dailyScores'),
            createdAt=response.get('createdAt'),
            realm=Realm.gen(response.get('realm'))
        )
        return instance


def gen_list(response):
    if response is None:
        return []
    return [gen(v) for v in response]
