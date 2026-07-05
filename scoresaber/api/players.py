
from __future__ import annotations

# load modules
import os

from requests_api import request

from ..entity import Player, PlayerCollection, PlayerScoreCollection
from .utils import build_query

# const
SERVER = 'https://scoresaber.com'
if 'USER_AGENT' in os.environ.keys():
    USER_AGENT = os.environ['USER_AGENT']
else:
    USER_AGENT = ''


# definition
async def get_players(
    #
    search: str = '',
    #
    page: int = 0,
    # Filter by ISO 3166-1 alpha-2 code (comma delimitered)
    countries: str = '',
    # (default true)
    withMetadata: bool = False
) -> PlayerCollection:
    """
    GET /api/players
    """

    # prepare query
    query = build_query(
        search=search if search else None,
        countries=countries if countries else None,
        page=page if page > 0 else None,
        withMetadata='true' if withMetadata else None
    )

    # request
    request_url = f'{SERVER}/api/players{query}'
    try:
        response_dict = await request.get(request_url, user_agent=USER_AGENT)
    except Exception as e:
        raise RuntimeError(f"Failed to fetch {request_url}: {e}") from e
    return PlayerCollection.gen(response_dict)


async def get_players_count(
    #
    search: str = '',
    # Filter by ISO 3166-1 alpha-2 code (comma delimitered)
    countries: str = ''
) -> int:
    """
    GET /api/players/count
    """

    # prepare query
    query = build_query(
        search=search if search else None,
        countries=countries if countries else None
    )

    # request
    request_url = f'{SERVER}/api/players/count{query}'
    try:
        count_value = await request.get(request_url, user_agent=USER_AGENT)
    except Exception as e:
        raise RuntimeError(f"Failed to fetch {request_url}: {e}") from e
    return count_value


async def get_player_basic(
    #
    playerId: str
) -> Player:
    """
    GET /api/player/{playerId}/basic
    """

    # request
    request_url = f'{SERVER}/api/player/{playerId}/basic'
    try:
        response_dict = await request.get(request_url, user_agent=USER_AGENT)
    except Exception as e:
        raise RuntimeError(f"Failed to fetch {request_url}: {e}") from e
    return Player.gen(response_dict)


async def get_player_full(
    #
    playerId: str
) -> Player:
    """
    GET /api/player/{playerId}/full
    """

    # request
    request_url = f'{SERVER}/api/player/{playerId}/full'
    try:
        response_dict = await request.get(request_url, user_agent=USER_AGENT)
    except Exception as e:
        raise RuntimeError(f"Failed to fetch {request_url}: {e}") from e
    return Player.gen(response_dict)


async def get_player_scores(
    #
    playerId: str,
    # The amount of scores to return
    limit: int = 0,
    # Available values : top, recent
    sort: str = '',
    # Page
    page: int = 0,
    # (default true)
    withMetadata: bool = False
) -> PlayerScoreCollection:
    """
    GET /api/player/{playerId}/scores
    """

    # prepare query
    query = build_query(
        limit=limit if limit > 0 else None,
        sort=sort if (sort == 'top') or (sort == 'recent') else None,
        page=page if page > 0 else None,
        withMetadata='true' if withMetadata else None
    )

    # request
    request_url = f'{SERVER}/api/player/{playerId}/scores{query}'
    try:
        response_dict = await request.get(request_url, user_agent=USER_AGENT)
    except Exception as e:
        raise RuntimeError(f"Failed to fetch {request_url}: {e}") from e
    return PlayerScoreCollection.gen(response_dict)
