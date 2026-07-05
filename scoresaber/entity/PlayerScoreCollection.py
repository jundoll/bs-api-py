from __future__ import annotations

# load modules
from dataclasses import dataclass
from typing import List, Optional

from . import Metadata, PlayerScore


# definition class
@dataclass(frozen=True)
class PlayerScoreCollection:

    playerScores: Optional[List[PlayerScore.PlayerScore]]
    metadata:  Optional[Metadata.Metadata]


# definition function
def gen(response):

    if response is not None:
        instance = PlayerScoreCollection(
            playerScores=PlayerScore.gen_list(response.get('playerScores')),
            metadata=Metadata.gen(response.get('metadata'))
        )
        return instance


def gen_list(response):
    if response is None:
        return []
    return [gen(v) for v in response]
