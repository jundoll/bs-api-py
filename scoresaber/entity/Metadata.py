# load modules
from dataclasses import dataclass
from typing import Optional


# definition class
@dataclass(frozen=True)
class Metadata:

    total: Optional[float]
    page: Optional[float]
    itemsPerPage: Optional[float]


# definition function
def gen(response):

    if response is not None:
        instance = Metadata(
            total=response.get('total'),
            page=response.get('page'),
            itemsPerPage=response.get('itemsPerPage')
        )
        return instance


def gen_list(response):
    if response is None:
        return []
    return [gen(v) for v in response]
