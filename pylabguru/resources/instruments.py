from typing import Dict, Any, Optional
from .base import BaseResource


class InstrumentsResource(BaseResource):
    """Resource for managing laboratory instruments."""

    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "instruments"

    def list_v2(
        self,
        page: Optional[int] = None,
        meta: Optional[bool] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """
        List instruments using the V2 API endpoint (stable version).
        V1 endpoint is deprecated as of version 6.28.

        Args:
            page: Page number for pagination
            meta: Include metadata in response
            **kwargs: Additional filter parameters

        Returns:
            List of instruments with optional metadata
        """
        from ..utils import build_query_params

        params = build_query_params(
            page=page,
            meta='true' if meta else None,
            **kwargs
        )

        endpoint = f"/api/v2/{self.resource_name}"
        response = self.client.get(endpoint, params=params)
        return response.json()