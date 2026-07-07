from __future__ import annotations

# load modules
from dataclasses import dataclass


# definition class
@dataclass(frozen=True)
class PinnedScore:
    """ScoreSaberのピン留めスコア情報を表すエンティティクラス。"""
    score: object | None
    leaderboard: object | None
    comment: str | None

    @classmethod
    def gen(cls, response: dict | None) -> PinnedScore | None:
        from .ScoreV2 import ScoreV2
        from .LeaderboardInfoV2 import LeaderboardInfoV2
        if response is not None:
            instance = cls(
                score=ScoreV2.gen(response.get('score')),
                leaderboard=LeaderboardInfoV2.gen(response.get('leaderboard')),
                comment=response.get('comment')
            )
            return instance

    @classmethod
    def gen_list(cls, response: dict | list | None) -> list[PinnedScore | None]:
        if response is None:
            return []
        return [cls.gen(v) for v in response]
