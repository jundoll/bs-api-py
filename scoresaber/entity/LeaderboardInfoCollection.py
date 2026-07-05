from __future__ import annotations

# load modules
from dataclasses import dataclass
from typing import List, Union

from . import LeaderboardInfo, Metadata


# definition class
@dataclass(frozen=True)
class LeaderboardInfoCollection:

    leaderboards: Union[List[LeaderboardInfo.LeaderboardInfo], List, None]
    metadata:  Union[Metadata.Metadata, None]

    @staticmethod
    def gen(response):
        if response is not None:
            instance = LeaderboardInfoCollection(
                leaderboards=LeaderboardInfo.gen_list(
                    response.get('leaderboards')),
                metadata=Metadata.gen(response.get('metadata'))
            )
            return instance

    @staticmethod
    def gen_list(response):
        if response is None:
            return []
        return [LeaderboardInfoCollection.gen(v) for v in response]
