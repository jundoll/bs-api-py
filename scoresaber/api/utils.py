from urllib.parse import quote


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
            query_list.append(f'{key}={quote(str(value))}')
    return f'?{"&".join(query_list)}' if query_list else ''