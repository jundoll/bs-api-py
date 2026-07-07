from __future__ import annotations

# load modules
from dataclasses import dataclass

from .PlayerV2 import PlayerV2
from .MetadataV2 import MetadataV2


# definition class
@dataclass(frozen=True)
class PlayerCollectionV2:
    """ScoreSaber v2のプレイヤーコレクションを表すエンティティクラス。"""
    data: list[PlayerV2 | None] | None
    metadata: MetadataV2 | None

    @classmethod
    def gen(cls, response: dict | None) -> PlayerCollectionV2 | None:
        if response is not None:
            instance = cls(
                data=PlayerV2.gen_list(response.get('data')),
                metadata=MetadataV2.gen(response.get('metadata'))
            )
            return instance

    @classmethod
    def gen_list(cls, response: dict | list | None) -> list[PlayerCollectionV2 | None]:
        if response is None:
            return []
        return [cls.gen(v) for v in response]
