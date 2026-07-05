# load modules
from dataclasses import dataclass
from typing import Optional


# definition class
@dataclass(frozen=True)
class PlayerV2:

    id: str
    name: str
    playerNameInGame: str
    avatar: str
    avatarVersion: float
    country: str
    role: Optional[str]
    permissions: float

    @staticmethod
    def gen(response):
        if response is not None:
            instance = PlayerV2(
                id=response.get('id'),
                name=response.get('name'),
                playerNameInGame=response.get('playerNameInGame'),
                avatar=response.get('avatar'),
                avatarVersion=response.get('avatarVersion'),
                country=response.get('country'),
                role=response.get('role'),
                permissions=response.get('permissions')
            )
            return instance

    @staticmethod
    def gen_list(response):
        if response is None:
            return []
        return [PlayerV2.gen(v) for v in response]
