# load modules
from dataclasses import dataclass
from typing import Optional


# definition class
@dataclass(frozen=True)
class MetadataV2:

    page: Optional[float]
    itemsPerPage: Optional[float]
    totalItems: Optional[float]
    totalPages: Optional[float]


    @staticmethod
    def gen(response):
        if response is not None:
            instance = MetadataV2(
                page=response.get('page'),
                itemsPerPage=response.get('itemsPerPage'),
                totalItems=response.get('totalItems'),
                totalPages=response.get('totalPages')
            )
            return instance

    @staticmethod
    def gen_list(response):
        if response is None:
            return []
        return [MetadataV2.gen(v) for v in response]
