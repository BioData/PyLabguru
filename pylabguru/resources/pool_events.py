from typing import Dict, Any, Optional, List
from .base import BaseResource


class PoolEventsResource(BaseResource):
    """Resource for managing sample pooling actions."""

    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "pool_events"

    def create_pool(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create a sample pooling event.

        Args:
            data: Pool event data including sample IDs and pooling details

        Returns:
            Created pool event response
        """
        endpoint = self._get_endpoint_path(self.resource_name)
        response = self.client.post(endpoint, json=data)
        return response.json()
