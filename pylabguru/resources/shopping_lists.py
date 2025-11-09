from typing import Dict, Any, Optional
from .base import BaseResource


class ShoppingListsResource(BaseResource):
    """Resource for managing shopping list items."""

    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "shopping_list"

    def add_item(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Add an item to the shopping list.

        Args:
            data: Shopping list item data including item details

        Returns:
            Response from the API
        """
        endpoint = self._get_endpoint_path("shopping_list/add_item")
        response = self.client.post(endpoint, json=data)
        return response.json()
