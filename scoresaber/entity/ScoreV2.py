from __future__ import annotations

# load modules
from dataclasses import dataclass
from typing import List, Optional

from .PlayerV2 import PlayerV2
from .Device import Device


# definition class
@dataclass(frozen=True)
class ScoreV2:

    id: float
    rank: float
    unmodifiedScore: float
    modifiedScore: float
    accuracy: float
    pp: float
    weight: float
    mods: Optional[List[str]]
    badCuts: float
    missedNotes: float
    maxCombo: float
    fullCombo: bool
    hasReplay: bool
    personalBest: bool
    legacyHmdId: Optional[float]
    version: Optional[str]
    playOutcome: str
    playOutcomeTime: Optional[str]
    createdAt: str
    player: Optional[PlayerV2]
    device: Optional[Device]

    @staticmethod
    def gen(response):
        if response is not None:
            instance = ScoreV2(
                id=response.get('id'),
                rank=response.get('rank'),
                unmodifiedScore=response.get('unmodifiedScore'),
                modifiedScore=response.get('modifiedScore'),
                accuracy=response.get('accuracy'),
                pp=response.get('pp'),
                weight=response.get('weight'),
                mods=response.get('mods'),
                badCuts=response.get('badCuts'),
                missedNotes=response.get('missedNotes'),
                maxCombo=response.get('maxCombo'),
                fullCombo=response.get('fullCombo'),
                hasReplay=response.get('hasReplay'),
                personalBest=response.get('personalBest'),
                legacyHmdId=response.get('legacyHmdId'),
                version=response.get('version'),
                playOutcome=response.get('playOutcome'),
                playOutcomeTime=response.get('playOutcomeTime'),
                createdAt=response.get('createdAt'),
                player=PlayerV2.gen(response.get('player')),
                device=Device.gen(response.get('device'))
            )
            return instance

    @staticmethod
    def gen_list(response):
        if response is None:
            return []
        return [ScoreV2.gen(v) for v in response]
