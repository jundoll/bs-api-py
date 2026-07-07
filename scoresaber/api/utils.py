import os
from typing import Any
from urllib.parse import quote

from requests_api import request


# Server configuration
SERVER = 'https://scoresaber.com'
if 'USER_AGENT' in os.environ.keys():
    USER_AGENT = os.environ['USER_AGENT']
else:
    USER_AGENT = ''


def build_query(**kwargs) -> str:
    """Build a URL query string from keyword arguments.

    Args:
        **kwargs: Query parameters to include. Falsy values are excluded.

    Returns:
        A URL query string starting with '?' or an empty string if no
        parameters.
    """
    query_list = []
    for key, value in kwargs.items():
        if value:
            param_key = 'from' if key == 'from_' else key
            query_list.append(f'{param_key}={quote(str(value))}')
    return f'?{"&".join(query_list)}' if query_list else ''


async def fetch_json(request_url: str) -> Any:
    """Fetch JSON data from the given URL with error handling.

    Args:
        request_url: The URL to fetch.

    Returns:
        The JSON response.

    Raises:
        RuntimeError: If the request fails.
    """
    try:
        response = await request.get(request_url, user_agent=USER_AGENT)
    except Exception as e:
        raise RuntimeError(f"Failed to fetch {request_url}: {e}") from e
    return response
