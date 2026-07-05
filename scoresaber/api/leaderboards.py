
from __future__ import annotations

# load modules
import os

from requests_api import request

from ..entity import (Difficulty, DifficultyV2, LeaderboardInfo,
                      LeaderboardInfoCollection, LeaderboardInfoCollectionV2,
                      LeaderboardInfoV2, ScoreCollection, ScoreCollectionV2)
from typing import List
from .utils import build_query

# const
SERVER = 'https://scoresaber.com'
if 'USER_AGENT' in os.environ.keys():
    USER_AGENT = os.environ['USER_AGENT']
else:
    USER_AGENT = ''


# definition
async def get_leaderboards(
    #
    search: str = '',
    # Filter by verified (⚠️️deprecation notice)
    verified: bool = False,
    # Filter by ranked
    ranked: bool = False,
    # Filter by qualified
    qualified: bool = False,
    # Filter by loved
    loved: bool = False,
    # Filter by minimum star value
    minStar: float = -1,
    # Filter by maxiumum star value
    maxStar: float = -1,
    # Which category to sort by (0 = trending, date ranked = 1, scores set = 2, star difficulty = 3, author = 4)
    category: int = -1,
    # Which direction to sort (0 = descending, 1 = ascending)
    sort: int = -1,
    # Only return one leaderboard of each id
    unique: bool = False,
    #
    page: int = 0,
    # (default true)
    withMetadata: bool = False
) -> LeaderboardInfoCollection:
    """
    GET /api/leaderboards
    """

    # prepare query
    query = build_query(
        search=search if search else None,
        verified='true' if verified else None,
        ranked='true' if ranked else None,
        qualified='true' if qualified else None,
        loved='true' if loved else None,
        minStar=minStar if minStar >= 0 else None,
        maxStar=maxStar if maxStar >= 0 else None,
        category=category if (category >= 0) & (category <= 4) else None,
        sort=sort if (sort >= 0) & (sort <= 1) else None,
        unique='true' if unique else None,
        page=page if page > 0 else None,
        withMetadata='true' if withMetadata else None
    )

    # request
    request_url = f'{SERVER}/api/leaderboards{query}'
    try:
        response_dict = await request.get(request_url, user_agent=USER_AGENT)
    except Exception as e:
        raise RuntimeError(f"Failed to fetch {request_url}: {e}") from e
    return LeaderboardInfoCollection.gen(response_dict)


async def get_leaderboard_info_by_id(
    # ScoreSaber leaderboardId
    leaderboardId: float
) -> LeaderboardInfo:
    """
    GET /api/leaderboard/by-id/{leaderboardId}/info
    """

    # request
    request_url = f'{SERVER}/api/leaderboard/by-id/{leaderboardId}/info'
    try:
        response_dict = await request.get(request_url, user_agent=USER_AGENT)
    except Exception as e:
        raise RuntimeError(f"Failed to fetch {request_url}: {e}") from e
    return LeaderboardInfo.gen(response_dict)


async def get_leaderboard_info_by_hash(
    # Map hash
    hash: str,
    # (1 = Easy, 3 = Normal, 5 = Hard, 7 = Expert, 9 = Expert+)
    difficulty: int = 1,
    # (e.g SoloStandard)
    gameMode: str = ''
) -> LeaderboardInfo:
    """
    GET /api/leaderboard/by-hash/{hash}/info
    """

    # prepare query
    query_list = []
    if (difficulty > 0) and (difficulty <= 9):
        query_list.append(f'difficulty={difficulty}')
    if gameMode:
        query_list.append(f'gameMode={gameMode}')
    if len(query_list) > 0:
        query = f'?{"&".join(query_list)}'
    else:
        query = ''

    # request
    request_url = f'{SERVER}/api/leaderboard/by-hash/{hash}/info{query}'
    try:
        response_dict = await request.get(request_url, user_agent=USER_AGENT)
    except Exception as e:
        raise RuntimeError(f"Failed to fetch {request_url}: {e}") from e
    return LeaderboardInfo.gen(response_dict)


async def get_leaderboard_scores_by_id(
    # ScoreSaber leaderboardId
    leaderboardId: float,
    # Filter by ISO 3166-1 alpha-2 code (comma delimitered)
    countries: str = '',
    #
    search: str = '',
    #
    page: int = 0,
    # (default true)
    withMetadata: bool = False
) -> ScoreCollection:
    """
    GET /api/leaderboard/by-id/{leaderboardId}/scores
    """

    # prepare query
    query = build_query(
        countries=countries if countries else None,
        search=search if search else None,
        page=page if page > 0 else None,
        withMetadata='true' if withMetadata else None
    )

    # request
    request_url = f'{SERVER}/api/leaderboard/by-id/{leaderboardId}/scores{query}'
    try:
        response_dict = await request.get(request_url, user_agent=USER_AGENT)
    except Exception as e:
        raise RuntimeError(f"Failed to fetch {request_url}: {e}") from e
    return ScoreCollection.gen(response_dict)


async def get_leaderboard_scores_by_hash(
    # Map hash
    hash: str,
    # (1 = Easy, 3 = Normal, 5 = Hard, 7 = Expert, 9 = Expert+)
    difficulty: int = 1,
    # Filter by ISO 3166-1 alpha-2 code (comma delimitered)
    countries: str = '',
    #
    search: str = '',
    #
    page: int = 0,
    # (e.g SoloStandard)
    gameMode: str = '',
    # (default true)
    withMetadata: bool = False
) -> ScoreCollection:
    """
    GET /api/leaderboard/by-hash/{hash}/scores
    """

    # prepare query
    query = build_query(
        difficulty=difficulty if (difficulty > 0) and (difficulty <= 9) else None,
        countries=countries if countries else None,
        search=search if search else None,
        page=page if page > 0 else None,
        gameMode=gameMode if gameMode else None,
        withMetadata='true' if withMetadata else None
    )

    # request
    request_url = f'{SERVER}/api/leaderboard/by-hash/{hash}/scores{query}'
    try:
        response_dict = await request.get(request_url, user_agent=USER_AGENT)
    except Exception as e:
        raise RuntimeError(f"Failed to fetch {request_url}: {e}") from e
    return ScoreCollection.gen(response_dict)


async def get_leaderboard_difficulties_by_hash(
    # Map hash
    hash: str
) -> List[Difficulty.Difficulty]:
    """
    GET /api/leaderboard/get-difficulties/{hash}
    """

    # request
    request_url = f'{SERVER}/api/leaderboard/get-difficulties/{hash}'
    try:
        response_dict = await request.get(request_url, user_agent=USER_AGENT)
    except Exception as e:
        raise RuntimeError(f"Failed to fetch {request_url}: {e}") from e
    return Difficulty.gen_list(response_dict)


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
) -> LeaderboardInfoCollectionV2:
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
    try:
        response_dict = await request.get(request_url, user_agent=USER_AGENT)
    except Exception as e:
        raise RuntimeError(f"Failed to fetch {request_url}: {e}") from e
    return LeaderboardInfoCollectionV2.gen(response_dict)


async def get_leaderboard_info_by_id_v2(
    # ScoreSaber leaderboardId
    leaderboardId: float
) -> LeaderboardInfoV2:
    """
    GET /api/v2/leaderboards/{leaderboardId}
    """

    # request
    request_url = f'{SERVER}/api/v2/leaderboards/{leaderboardId}'
    try:
        response_dict = await request.get(request_url, user_agent=USER_AGENT)
    except Exception as e:
        raise RuntimeError(f"Failed to fetch {request_url}: {e}") from e
    return LeaderboardInfoV2.gen(response_dict)


async def get_leaderboard_scores_by_id_v2(
    # ScoreSaber leaderboardId
    leaderboardId: float,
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
) -> ScoreCollectionV2:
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
    try:
        response_dict = await request.get(request_url, user_agent=USER_AGENT)
    except Exception as e:
        raise RuntimeError(f"Failed to fetch {request_url}: {e}") from e
    return ScoreCollectionV2.gen(response_dict)


async def get_leaderboard_difficulties_by_hash_v2(
    # Map hash
    hash: str
) -> List[DifficultyV2.DifficultyV2]:
    """
    GET /api/v2/leaderboards/hash/{hash}
    """

    # request
    request_url = f'{SERVER}/api/v2/leaderboards/hash/{hash}'
    try:
        response_dict = await request.get(request_url, user_agent=USER_AGENT)
    except Exception as e:
        raise RuntimeError(f"Failed to fetch {request_url}: {e}") from e
    return DifficultyV2.gen_list(response_dict)
