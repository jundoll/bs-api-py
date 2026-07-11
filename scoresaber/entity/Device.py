from __future__ import annotations

# load modules
from dataclasses import dataclass


# definition class
@dataclass(frozen=True)
class Device:
    """ScoreSaberのデバイス情報を表すエンティティクラス。"""
    hmd: str | None
    controllerLeft: str | None
    controllerRight: str | None

    @classmethod
    def gen(cls, response: dict | None) -> Device | None:
        if response is not None:
            instance = cls(
                hmd=response.get('hmd'),
                controllerLeft=response.get('controllerLeft'),
                controllerRight=response.get('controllerRight')
            )
            return instance

    @classmethod
    def gen_list(cls, response: dict | list | None) -> list[Device | None]:
        if response is None:
            return []
        return [cls.gen(v) for v in response]
