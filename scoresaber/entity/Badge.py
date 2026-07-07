from __future__ import annotations

# load modules
from dataclasses import dataclass


# definition class
@dataclass(frozen=True)
class Badge:
    """ScoreSaberのバッジ情報を表すエンティティクラス。"""
    id: float | None
    image: str | None
    description: str | None

    @classmethod
    def gen(cls, response: dict | None) -> Badge | None:
        if response is not None:
            instance = cls(
                id=response.get('id'),
                image=response.get('image'),
                description=response.get('description')
            )
            return instance

    @classmethod
    def gen_list(cls, response: dict | list | None) -> list[Badge | None]:
        if response is None:
            return []
        return [cls.gen(v) for v in response]