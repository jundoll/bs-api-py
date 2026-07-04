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
    modifierValues: str
    stars: float
    rankedAt: Optional[str]
    qualifiedAt: Optional[str]
    lovedAt: Optional[str]


# definition function
def gen(response):

    if response is not None:
        instance = Realm(
            realmId=response.get('realmId'),
            realmName=response.get('realmName'),
            leaderboardStatus=response.get('leaderboardStatus'),
            positiveModifiers=response.get('positiveModifiers'),
            modifierValues=response.get('modifierValues'),
            stars=response.get('stars'),
            rankedAt=response.get('rankedAt'),
            qualifiedAt=response.get('qualifiedAt'),
            lovedAt=response.get('lovedAt')
        )
        return instance


def gen_list(response):
    if response is None:
        return []
    return [gen(v) for v in response]
