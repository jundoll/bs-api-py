from __future__ import annotations

# load modules
from dataclasses import dataclass

from .PlayerStatsV2 import PlayerStatsV2
from .Badge import Badge
from .PinnedScore import PinnedScore
from .ProfileCustomization import ProfileCustomization


# definition class
@dataclass(frozen=True)
class PlayerV2:
    """ScoreSaber v2のプレイヤー情報を表すエンティティクラス。"""
    id: str | None
    name: str | None
    playerNameInGame: str | None
    avatar: str | None
    avatarVersion: float | None
    country: str | None
    role: str | None
    permissions: float | None
    banned: bool | None
    silenced: bool | None
    inactive: bool | None
    stats: PlayerStatsV2 | None
    bio: str | None
    vanity: str | None
    createdAt: str | None
    lastSeenAt: str | None
    badges: list[Badge | None] | None
    pinnedScores: list[PinnedScore | None] | None
    followers: float | None
    following: float | None
    profileCustomization: ProfileCustomization | None

    @classmethod
    def gen(cls, response: dict | None) -> PlayerV2 | None:
        if response is not None:
            instance = cls(
                id=response.get('id'),
                name=response.get('name'),
                playerNameInGame=response.get('playerNameInGame'),
                avatar=response.get('avatar'),
                avatarVersion=response.get('avatarVersion'),
                country=response.get('country'),
                role=response.get('role'),
                permissions=response.get('permissions'),
                banned=response.get('banned'),
                silenced=response.get('silenced'),
                inactive=response.get('inactive'),
                stats=PlayerStatsV2.gen(response.get('stats')),
                bio=response.get('bio'),
                vanity=response.get('vanity'),
                createdAt=response.get('createdAt'),
                lastSeenAt=response.get('lastSeenAt'),
                badges=Badge.gen_list(response.get('badges')),
                pinnedScores=PinnedScore.gen_list(response.get('pinnedScores')),
                followers=response.get('followers'),
                following=response.get('following'),
                profileCustomization=ProfileCustomization.gen(response.get('profileCustomization'))
            )
            return instance

    @classmethod
    def gen_list(cls, response: dict | list | None) -> list[PlayerV2 | None]:
        if response is None:
            return []
        return [cls.gen(v) for v in response]
