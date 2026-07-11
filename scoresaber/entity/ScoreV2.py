from __future__ import annotations

# load modules
from dataclasses import dataclass

from .PlayerV2 import PlayerV2
from .Device import Device


# definition class
@dataclass(frozen=True)
class ScoreV2:
    """ScoreSaber v2のスコア情報を表すエンティティクラス。"""
    id: float | None
    rank: float | None
    unmodifiedScore: float | None
    modifiedScore: float | None
    accuracy: float | None
    pp: float | None
    weight: float | None
    mods: list[str] | None
    badCuts: float | None
    missedNotes: float | None
    maxCombo: float | None
    fullCombo: bool | None
    hasReplay: bool | None
    personalBest: bool | None
    legacyHmdId: float | None
    version: str | None
    playOutcome: str | None
    playOutcomeTime: str | None
    createdAt: str | None
    player: PlayerV2 | None
    device: Device | None

    @classmethod
    def gen(cls, response: dict | None) -> ScoreV2 | None:
        if response is not None:
            instance = cls(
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

    @classmethod
    def gen_list(cls, response: dict | list | None) -> list[ScoreV2 | None]:
        if response is None:
            return []
        return [cls.gen(v) for v in response]
