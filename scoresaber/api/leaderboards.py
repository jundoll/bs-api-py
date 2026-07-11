
from __future__ import annotations

# load modules
from ..entity import (DifficultyV2, LeaderboardInfoCollectionV2,
                      LeaderboardInfoV2, ScoreCollectionV2)
from .utils import build_query, fetch_json, SERVER


# definition
async def get_leaderboards_v2(
    # Page number
    page: int = 1,
    # Items per page (max: 100)
    limit: int = 14,
    # Filter by status. accepts a single value or comma-separated values
    # (e.g. "RANKED" or "RANKED,QUALIFIED")
    status: str = '',
    # Verified maps only
    verified: str = '',
    # Minimum star rating
    minStars: float = 0,
    # Maximum star rating
    maxStars: float = 0,
    # Search by song name (min 3 chars, max 64 chars)
    search: str = '',
    # Sort field (createdAt, rankedAt, stars, totalScores, dailyScores, trending)
    sortBy: str = '',
    # Sort direction (asc or desc)
    sortDirection: str = 'desc',
    # Realm ID (defaults to the active realm)
    realmId: int = 0
) -> LeaderboardInfoCollectionV2 | None:
    """
    GET /api/v2/leaderboards
    """

    # prepare query
    query = build_query(
        page=page if page > 0 else None,
        limit=limit if limit > 0 else None,
        status=status if status else None,
        verified=verified if verified else None,
        minStars=minStars if minStars > 0 else None,
        maxStars=maxStars if maxStars > 0 else None,
        search=search if len(search) >= 3 else None,
        sortBy=sortBy if sortBy else None,
        sortDirection=sortDirection if sortDirection else None,
        realmId=realmId if realmId > 0 else None
    )

    # request
    request_url = f'{SERVER}/api/v2/leaderboards{query}'
    response_dict = await fetch_json(request_url)
    return LeaderboardInfoCollectionV2.gen(response_dict)


async def get_leaderboard_info_by_id_v2(
    # ScoreSaber leaderboardId
    leaderboardId: int
) -> LeaderboardInfoV2 | None:
    """
    GET /api/v2/leaderboards/{leaderboardId}
    """

    # request
    request_url = f'{SERVER}/api/v2/leaderboards/{leaderboardId}'
    response_dict = await fetch_json(request_url)
    return LeaderboardInfoV2.gen(response_dict)


async def get_leaderboard_scores_by_id_v2(
    # ScoreSaber leaderboardId
    leaderboardId: int,
    # Page number
    page: int = 1,
    # Items per page (max: 100)
    limit: int = 12,
    # Score pivot mode ("player" or "friends")
    pivot: str = '',
    # Score country scope ("country", "region", or comma-separated codes like "US,CA")
    scope: str = '',
    # Exclude scores submitted with the NA modifier
    hideNA: str = '',
    # Search by player name (min 3 chars, max 32 chars)
    search: str = '',
    # Sort field ("score" or "timeSet")
    sort: str = 'score',
    # Sort direction ("asc" or "desc")
    sortDirection: str = 'desc',
    # Realm ID (defaults to the active realm)
    realmId: int = 0
) -> ScoreCollectionV2 | None:
    """
    GET /api/v2/leaderboards/{leaderboardId}/scores
    """

    # prepare query
    query = build_query(
        page=page if page > 0 else None,
        limit=limit if limit > 0 else None,
        pivot=pivot if pivot else None,
        scope=scope if scope else None,
        hideNA=hideNA if hideNA else None,
        search=search if len(search) >= 3 else None,
        sort=sort if sort else None,
        sortDirection=sortDirection if sortDirection else None,
        realmId=realmId if realmId > 0 else None
    )

    # request
    request_url = f'{SERVER}/api/v2/leaderboards/{leaderboardId}/scores{query}'
    response_dict = await fetch_json(request_url)
    return ScoreCollectionV2.gen(response_dict)


async def get_leaderboard_difficulties_by_hash_v2(
    # Map hash
    map_hash: str
) -> list[DifficultyV2 | None]:
    """
    GET /api/v2/leaderboards/hash/{map_hash}
    """

    # request
    request_url = f'{SERVER}/api/v2/leaderboards/hash/{map_hash}'
    response_dict = await fetch_json(request_url)
    return DifficultyV2.gen_list(response_dict)


async def get_leaderboard_by_hash_v2(
    # Map hash
    map_hash: str,
    # Game mode (e.g. SoloStandard)
    mode: str,
    # Difficulty (1 = Easy, 3 = Normal, 5 = Hard, 7 = Expert, 9 = Expert+)
    difficulty: int,
    # Realm ID (defaults to the active realm)
    realmId: int = 0
) -> LeaderboardInfoV2 | None:
    """
    GET /api/v2/leaderboards/hash/{hash}/{mode}/{difficulty}
    """

    # prepare query
    query = build_query(
        realmId=realmId if realmId > 0 else None
    )

    # request
    request_url = f'{SERVER}/api/v2/leaderboards/hash/{map_hash}/{mode}/{difficulty}{query}'
    response_dict = await fetch_json(request_url)
    return LeaderboardInfoV2.gen(response_dict)


async def get_leaderboard_scores_by_hash_v2(
    # Map hash
    map_hash: str,
    # Game mode (e.g. SoloStandard)
    mode: str,
    # Difficulty (1 = Easy, 3 = Normal, 5 = Hard, 7 = Expert, 9 = Expert+)
    difficulty: int,
    # Page number
    page: int = 1,
    # Items per page (max: 100)
    limit: int = 12,
    # Score pivot mode ("player" or "friends")
    pivot: str = '',
    # Score country scope ("country", "region", or comma-separated codes like "US,CA")
    scope: str = '',
    # Exclude scores submitted with the NA modifier
    hideNA: str = '',
    # Search by player name (min 3 chars, max 32 chars)
    search: str = '',
    # Sort field ("score" or "timeSet")
    sort: str = 'score',
    # Sort direction ("asc" or "desc")
    sortDirection: str = 'desc',
    # Realm ID (defaults to the active realm)
    realmId: int = 0
) -> ScoreCollectionV2 | None:
    """
    GET /api/v2/leaderboards/hash/{hash}/{mode}/{difficulty}/scores
    """

    # prepare query
    query = build_query(
        page=page if page > 0 else None,
        limit=limit if limit > 0 else None,
        pivot=pivot if pivot else None,
        scope=scope if scope else None,
        hideNA=hideNA if hideNA else None,
        search=search if len(search) >= 3 else None,
        sort=sort if sort else None,
        sortDirection=sortDirection if sortDirection else None,
        realmId=realmId if realmId > 0 else None
    )

    # request
    request_url = f'{SERVER}/api/v2/leaderboards/hash/{map_hash}/{mode}/{difficulty}/scores{query}'
    response_dict = await fetch_json(request_url)
    return ScoreCollectionV2.gen(response_dict)
