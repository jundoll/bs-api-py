# load modules
from dataclasses import dataclass
from typing import Optional


# definition class
@dataclass(frozen=True)
class Realm:

    realmId: float
    realmName: str
    leaderboardStatus: str
    positiveModifiers: bool
    stars: float
    rankedAt: Optional[str]
    qualifiedAt: Optional[str]
    lovedAt: Optional[str]

    @staticmethod
    def gen(response):
        if response is not None:
            instance = Realm(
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

    @staticmethod
    def gen_list(response):
        if response is None:
            return []
        return [Realm.gen(v) for v in response]
