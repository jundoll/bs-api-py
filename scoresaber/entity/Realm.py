from __future__ import annotations

# load modules
from dataclasses import dataclass


# definition class
@dataclass(frozen=True)
class Realm:
    """ScoreSaberのレルム情報を表すエンティティクラス。"""
    realmId: float | None
    realmName: str | None
    leaderboardStatus: str | None
    positiveModifiers: bool | None
    stars: float | None
    rankedAt: str | None
    qualifiedAt: str | None
    lovedAt: str | None

    @classmethod
    def gen(cls, response: dict | None) -> Realm | None:
        if response is not None:
            instance = cls(
                realmId=response.get('realmId'),
                realmName=response.get('realmName'),
                leaderboardStatus=response.get('leaderboardStatus'),
                positiveModifiers=response.get('positiveModifiers'),
                stars=response.get('stars'),
                rankedAt=response.get('rankedAt'),
                qualifiedAt=response.get('qualifiedAt'),
                lovedAt=response.get('lovedAt')
            )
            return instance

    @classmethod
    def gen_list(cls, response: dict | list | None) -> list[Realm | None]:
        if response is None:
            return []
        return [cls.gen(v) for v in response]
