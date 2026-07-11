from __future__ import annotations

# load modules
from dataclasses import dataclass


# definition class
@dataclass(frozen=True)
class MetadataV2:
    """ScoreSaber v2のメタデータ情報を表すエンティティクラス。"""
    page: float | None
    itemsPerPage: float | None
    totalItems: float | None
    totalPages: float | None


    @classmethod
    def gen(cls, response: dict | None) -> MetadataV2 | None:
        if response is not None:
            instance = cls(
                page=response.get('page'),
                itemsPerPage=response.get('itemsPerPage'),
                totalItems=response.get('totalItems'),
                totalPages=response.get('totalPages')
            )
            return instance

    @classmethod
    def gen_list(cls, response: dict | list | None) -> list[MetadataV2 | None]:
        if response is None:
            return []
        return [cls.gen(v) for v in response]
