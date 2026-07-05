from __future__ import annotations

# load modules
from dataclasses import dataclass
from typing import List, Union

from .ScoreV2 import ScoreV2
from .MetadataV2 import MetadataV2


# definition class
@dataclass(frozen=True)
class ScoreCollectionV2:

    data: Union[List[ScoreV2], List, None]
    metadata: Union[MetadataV2, None]

    @staticmethod
    def gen(response):
        if response is not None:
            instance = ScoreCollectionV2(
                data=ScoreV2.gen_list(response.get('data')),
                metadata=MetadataV2.gen(response.get('metadata'))
            )
            return instance

    @staticmethod
    def gen_list(response):
        if response is None:
            return []
        return [ScoreCollectionV2.gen(v) for v in response]
