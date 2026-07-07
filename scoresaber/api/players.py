from __future__ import annotations

# load modules
from ..entity import (PlayerCollectionV2, PlayerV2, ScoreCollectionV2)
from .utils import build_query, fetch_json, SERVER


# definition
async def get_players_v2(
    # Page number
    page: int = 1,
    # Items per page (max: 100)
    limit: int = 50,
    # Comma-separated country codes. Takes precedence over scope when both are provided
    countries: str = '',
    # Authenticated viewer country or region filter for game clients
    scope: str = '',
    # Search by player name (min 3 chars)
    search: str = '',
    # Realm ID (defaults to the active realm)
    realmId: int = 0,
    # Include inactive players
    includeInactive: str = '',
    # Only include players currently visible in public live presence
    live: str = '',
    # Sort field
    sort: str = '',
    # Sort direction (defaults vary by field)
    sortDirection: str = '',
    # Player listing pivot mode. player centers results around the authenticated viewer; friends limits to friends
    pivot: str = ''
) -> PlayerCollectionV2 | None:
    """
    GET /api/v2/players
    """

    # prepare query
    query = build_query(
        page=page if page > 0 else None,
        limit=limit if limit > 0 else None,
        countries=countries if countries else None,
        scope=scope if scope else None,
        search=search if len(search) >= 3 else None,
        realmId=realmId if realmId > 0 else None,
        includeInactive=includeInactive if includeInactive else None,
        live=live if live else None,
        sort=sort if sort else None,
        sortDirection=sortDirection if sortDirection else None,
        pivot=pivot if pivot else None
    )

    # request
    request_url = f'{SERVER}/api/v2/players{query}'
    response_dict = await fetch_json(request_url)
    return PlayerCollectionV2.gen(response_dict)


async def get_players_count_v2(
    # Realm ID (defaults to the active realm)
    realmId: int = 0,
    # Include inactive players
    includeInactive: str = '',
    # Only count players currently visible in public live presence
    live: str = ''
) -> int | None:
    """
    GET /api/v2/players/count
    """

    # prepare query
    query = build_query(
        realmId=realmId if realmId > 0 else None,
        includeInactive=includeInactive if includeInactive else None,
        live=live if live else None
    )

    # request
    request_url = f'{SERVER}/api/v2/players/count{query}'
    response_dict = await fetch_json(request_url)
    return response_dict.get('count') if response_dict else None


async def get_player_by_vanity_v2(
    # Vanity URL slug
    slug: str,
    # Realm ID (defaults to the active realm)
    realmId: int = 0
) -> PlayerV2 | None:
    """
    GET /api/v2/players/vanity/{slug}
    """

    # prepare query
    query = build_query(
        realmId=realmId if realmId > 0 else None
    )

    # request
    request_url = f'{SERVER}/api/v2/players/vanity/{slug}{query}'
    response_dict = await fetch_json(request_url)
    return PlayerV2.gen(response_dict)


async def get_player_by_id_v2(
    # ScoreSaber player ID
    playerId: str,
    # Realm ID (defaults to the active realm)
    realmId: int = 0
) -> PlayerV2 | None:
    """
    GET /api/v2/players/{id}
    """

    # prepare query
    query = build_query(
        realmId=realmId if realmId > 0 else None
    )

    # request
    request_url = f'{SERVER}/api/v2/players/{playerId}{query}'
    response_dict = await fetch_json(request_url)
    return PlayerV2.gen(response_dict)


async def get_player_basic_v2(
    # ScoreSaber player ID
    playerId: str,
    # Realm ID (defaults to the active realm)
    realmId: int = 0
) -> PlayerV2 | None:
    """
    GET /api/v2/players/{id}/basic
    """

    # prepare query
    query = build_query(
        realmId=realmId if realmId > 0 else None
    )

    # request
    request_url = f'{SERVER}/api/v2/players/{playerId}/basic{query}'
    response_dict = await fetch_json(request_url)
    return PlayerV2.gen(response_dict)


async def get_player_scores_v2(
    # ScoreSaber player ID
    playerId: str,
    # Page number
    page: int = 1,
    # Items per page (max: 100)
    limit: int = 8,
    # Sort order (top, recent, oldest, accuracy)
    sort: str = 'top',
    # Search by song name (min 3 chars)
    search: str = '',
    # Personal best filter
    personalBest: str = '',
    # Leaderboard id
    leaderboardId: int = 0,
    # Map id
    mapId: int = 0,
    # Oldest score timestamp
    from_date: str = '',
    # Newest score timestamp
    to_date: str = '',
    # Replay availability filter
    hasReplay: str = '',
    # Realm ID (defaults to the active realm)
    realmId: int = 0
) -> ScoreCollectionV2 | None:
    """
    GET /api/v2/players/{id}/scores
    """

    # prepare query
    query = build_query(
        page=page if page > 0 else None,
        limit=limit if limit > 0 else None,
        sort=sort if sort else None,
        search=search if len(search) >= 3 else None,
        personalBest=personalBest if personalBest else None,
        leaderboardId=leaderboardId if leaderboardId > 0 else None,
        mapId=mapId if mapId > 0 else None,
        from_=from_date if from_date else None,
        to=to_date if to_date else None,
        hasReplay=hasReplay if hasReplay else None,
        realmId=realmId if realmId > 0 else None
    )

    # request
    request_url = f'{SERVER}/api/v2/players/{playerId}/scores{query}'
    response_dict = await fetch_json(request_url)
    return ScoreCollectionV2.gen(response_dict)


async def get_player_score_by_hash_v2(
    # ScoreSaber player ID
    playerId: str,
    # Map hash
    map_hash: str,
    # Game mode (e.g. SoloStandard)
    mode: str,
    # Difficulty (1 = Easy, 3 = Normal, 5 = Hard, 7 = Expert, 9 = Expert+)
    difficulty: int,
    # Realm ID (defaults to the active realm)
    realmId: int = 0
) -> ScoreCollectionV2 | None:
    """
    GET /api/v2/players/{id}/scores/hash/{hash}/{mode}/{difficulty}
    """

    # prepare query
    query = build_query(
        realmId=realmId if realmId > 0 else None
    )

    # request
    request_url = f'{SERVER}/api/v2/players/{playerId}/scores/hash/{map_hash}/{mode}/{difficulty}{query}'
    response_dict = await fetch_json(request_url)
    return ScoreCollectionV2.gen(response_dict)
