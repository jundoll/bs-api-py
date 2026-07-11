from __future__ import annotations

# load modules
from dataclasses import dataclass


# definition class
@dataclass(frozen=True)
class Map:
    """ScoreSaberのマップ情報を表すエンティティクラス。"""
    id: float | None
    hash: str | None
    bsid: str | None
    songName: str | None
    songSubName: str | None
    songAuthorName: str | None
    levelAuthorName: str | None
    bpm: float | None
    coverUrl: str | None
    verified: bool | None

    @classmethod
    def gen(cls, response: dict | None) -> Map | None:
        if response is not None:
            instance = cls(
                id=response.get('id'),
                hash=response.get('hash'),
                bsid=response.get('bsid'),
                songName=response.get('songName'),
                songSubName=response.get('songSubName'),
                songAuthorName=response.get('songAuthorName'),
                levelAuthorName=response.get('levelAuthorName'),
                bpm=response.get('bpm'),
                coverUrl=response.get('coverUrl'),
                verified=response.get('verified')
            )
            return instance

    @classmethod
    def gen_list(cls, response: dict | list | None) -> list[Map | None]:
        if response is None:
            return []
        return [cls.gen(v) for v in response]
