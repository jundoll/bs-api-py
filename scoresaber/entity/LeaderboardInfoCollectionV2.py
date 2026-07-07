from __future__ import annotations

# load modules
from dataclasses import dataclass

from .LeaderboardInfoV2 import LeaderboardInfoV2
from .MetadataV2 import MetadataV2


# definition class
@dataclass(frozen=True)
class LeaderboardInfoCollectionV2:
    """ScoreSaber v2のリーダーボード情報コレクションを表すエンティティクラス。"""
    data: list[LeaderboardInfoV2 | None] | None
    metadata: MetadataV2 | None

    @classmethod
    def gen(cls, response: dict | None) -> LeaderboardInfoCollectionV2 | None:
        if response is not None:
            instance = cls(
                data=LeaderboardInfoV2.gen_list(response.get('data')),
                metadata=MetadataV2.gen(response.get('metadata'))
            )
            return instance

    @classmethod
    def gen_list(cls, response: dict | list | None) -> list[LeaderboardInfoCollectionV2 | None]:
        if response is None:
            return []
        return [cls.gen(v) for v in response]
