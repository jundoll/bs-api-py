# load modules
from dataclasses import dataclass
from typing import Optional


# definition class
@dataclass(frozen=True)
class Map:

    id: float
    hash: str
    bsid: Optional[str]
    songName: str
    songSubName: str
    songAuthorName: str
    levelAuthorName: str
    bpm: float
    coverUrl: str
    verified: bool


    @staticmethod
    def gen(response):
        if response is not None:
            instance = Map(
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

    @staticmethod
    def gen_list(response):
        if response is None:
            return []
        return [Map.gen(v) for v in response]
