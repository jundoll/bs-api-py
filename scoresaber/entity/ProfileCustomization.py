from __future__ import annotations

# load modules
from dataclasses import dataclass
from typing import Any


# definition class
@dataclass(frozen=True)
class ProfileCustomization:
    """ScoreSaberのプロフィールカスタマイズ情報を表すエンティティクラス。"""
    backgroundImage: str | None
    backgroundImageVersion: float | None
    accentColor: str | None
    accentForegroundColor: str | None
    accentForegroundActiveColor: str | None
    supporterNameColorEnabled: bool | None
    badgeOrder: Any | None
    badgeComments: Any | None
    statOrder: Any | None
    enabledStatIds: Any | None
    chartMetricIds: Any | None
    sectionOrder: Any | None

    @classmethod
    def gen(cls, response: dict | None) -> ProfileCustomization | None:
        if response is not None:
            instance = cls(
                backgroundImage=response.get('backgroundImage'),
                backgroundImageVersion=response.get('backgroundImageVersion'),
                accentColor=response.get('accentColor'),
                accentForegroundColor=response.get('accentForegroundColor'),
                accentForegroundActiveColor=response.get('accentForegroundActiveColor'),
                supporterNameColorEnabled=response.get('supporterNameColorEnabled'),
                badgeOrder=response.get('badgeOrder'),
                badgeComments=response.get('badgeComments'),
                statOrder=response.get('statOrder'),
                enabledStatIds=response.get('enabledStatIds'),
                chartMetricIds=response.get('chartMetricIds'),
                sectionOrder=response.get('sectionOrder')
            )
            return instance

    @classmethod
    def gen_list(cls, response: dict | list | None) -> list[ProfileCustomization | None]:
        if response is None:
            return []
        return [cls.gen(v) for v in response]