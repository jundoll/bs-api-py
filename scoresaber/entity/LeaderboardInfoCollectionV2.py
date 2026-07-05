from __future__ import annotations

# load modules
from dataclasses import dataclass
from typing import List, Union

from . import LeaderboardInfoV2, MetadataV2


# definition class
@dataclass(frozen=True)
class LeaderboardInfoCollectionV2:

    data: Union[List[LeaderboardInfoV2.LeaderboardInfoV2], List, None]
    metadata: Union[MetadataV2.MetadataV2, None]


# definition function
def gen(response):

    if response is not None:
        instance = LeaderboardInfoCollectionV2(
            data=LeaderboardInfoV2.gen_list(response.get('data')),
            metadata=MetadataV2.gen(response.get('metadata'))
        )
        return instance


def gen_list(response):
    if response is None:
        return []
    return [gen(v) for v in response]
