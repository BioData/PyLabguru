from typing import Dict, Any, Optional


def build_query_params(**kwargs) -> Dict[str, Any]:
    """Build query parameters, filtering out None values."""
    return {k: v for k, v in kwargs.items() if v is not None}


def paginate_params(page: Optional[int] = None, per_page: Optional[int] = None) -> Dict[str, Any]:
    """Helper for pagination parameters."""
    params = {}
    if page is not None:
        params['page'] = page
    if per_page is not None:
        params['per_page'] = per_page
    return params