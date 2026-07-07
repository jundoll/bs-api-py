from __future__ import annotations

# load modules
from dataclasses import dataclass

from .ScoreV2 import ScoreV2
from .MetadataV2 import MetadataV2


# definition class
@dataclass(frozen=True)
class ScoreCollectionV2:
    """ScoreSaber v2のスコアコレクションを表すエンティティクラス。"""
    data: list[ScoreV2 | None] | None
    metadata: MetadataV2 | None

    @classmethod
    def gen(cls, response: dict | None) -> ScoreCollectionV2 | None:
        if response is not None:
            instance = cls(
                data=ScoreV2.gen_list(response.get('data')),
                metadata=MetadataV2.gen(response.get('metadata'))
            )
            return instance

    @classmethod
    def gen_list(cls, response: dict | list | None) -> list[ScoreCollectionV2 | None]:
        if response is None:
            return []
        return [cls.gen(v) for v in response]
