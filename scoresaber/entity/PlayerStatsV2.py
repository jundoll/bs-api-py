from __future__ import annotations

# load modules
from dataclasses import dataclass

from .Device import Device


# definition class
@dataclass(frozen=True)
class PlayerStatsV2:
    """ScoreSaber v2のプレイヤーステータス情報を表すエンティティクラス。"""
    realmId: float | None
    realmName: str | None
    rank: float | None
    countryRank: float | None
    totalPP: float | None
    plusOnePP: float | None
    totalScore: str | None
    totalRankedScore: str | None
    totalPlayedLeaderboards: float | None
    totalPlayedRankedLeaderboards: float | None
    totalSubmittedPlays: float | None
    totalReplayViews: float | None
    averageAccuracy: float | None
    weightedAverageAccuracy: float | None
    completionAccuracy: float | None
    device: Device | None

    @classmethod
    def gen(cls, response: dict | None) -> PlayerStatsV2 | None:
        if response is not None:
            instance = cls(
                realmId=response.get('realmId'),
                realmName=response.get('realmName'),
                rank=response.get('rank'),
                countryRank=response.get('countryRank'),
                totalPP=response.get('totalPP'),
                plusOnePP=response.get('plusOnePP'),
                totalScore=response.get('totalScore'),
                totalRankedScore=response.get('totalRankedScore'),
                totalPlayedLeaderboards=response.get('totalPlayedLeaderboards'),
                totalPlayedRankedLeaderboards=response.get('totalPlayedRankedLeaderboards'),
                totalSubmittedPlays=response.get('totalSubmittedPlays'),
                totalReplayViews=response.get('totalReplayViews'),
                averageAccuracy=response.get('averageAccuracy'),
                weightedAverageAccuracy=response.get('weightedAverageAccuracy'),
                completionAccuracy=response.get('completionAccuracy'),
                device=Device.gen(response.get('device'))
            )
            return instance

    @classmethod
    def gen_list(cls, response: dict | list | None) -> list[PlayerStatsV2 | None]:
        if response is None:
            return []
        return [cls.gen(v) for v in response]
