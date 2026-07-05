from __future__ import annotations

# load modules
from dataclasses import dataclass
from typing import Optional

from . import LeaderboardInfo, Score


# definition class
@dataclass(frozen=True)
class PlayerScore:

    score: Optional[Score.Score]
    leaderboard:  Optional[LeaderboardInfo.LeaderboardInfo]


# definition function
def gen(response):

    if response is not None:
        instance = PlayerScore(
            score=Score.gen(response.get('score')),
            leaderboard=LeaderboardInfo.gen(response.get('leaderboard'))
        )
        return instance


def gen_list(response):
    if response is None:
        return []
    return [gen(v) for v in response]
