from __future__ import annotations

# load modules
from dataclasses import dataclass
from typing import List, Optional

from . import Difficulty, Score


# definition class
@dataclass(frozen=True)
class LeaderboardInfo:

    id: float
    songHash: str
    songName: str
    songSubName: str
    songAuthorName: str
    levelAuthorName: str
    difficulty: Optional[Difficulty]
    maxScore: float
    createdDate: str
    rankedDate: str
    qualifiedDate: str
    lovedDate: str
    ranked: bool
    qualified: bool
    loved: bool
    maxPP: float
    stars: float
    positiveModifiers: bool
    plays: float
    dailyPlays: float
    coverImage: str
    playerScore: Optional[Score]
    difficulties: Optional[List[Difficulty]]


# definition function
def gen(response):

    if response is not None:
        instance = LeaderboardInfo(
            id=response.get('id'),
            songHash=response.get('songHash'),
            songName=response.get('songName'),
            songSubName=response.get('songSubName'),
            songAuthorName=response.get('songAuthorName'),
            levelAuthorName=response.get('levelAuthorName'),
            difficulty=Difficulty.gen(response.get('difficulty')),
            maxScore=response.get('maxScore'),
            createdDate=response.get('createdDate'),
            rankedDate=response.get('rankedDate'),
            qualifiedDate=response.get('qualifiedDate'),
            lovedDate=response.get('lovedDate'),
            ranked=response.get('ranked'),
            qualified=response.get('qualified'),
            loved=response.get('loved'),
            maxPP=response.get('maxPP'),
            stars=response.get('stars'),
            positiveModifiers=response.get('positiveModifiers'),
            plays=response.get('plays'),
            dailyPlays=response.get('dailyPlays'),
            coverImage=response.get('coverImage'),
            playerScore=Score.gen(response.get('playerScore')),
            difficulties=Difficulty.gen_list(response.get('difficulties'))
        )
        return instance


def gen_list(response):
    if response is None:
        return None
    if isinstance(response, dict):
        return [gen(response)]
    return [gen(v) for v in response] if response else []
