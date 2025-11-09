from typing import Dict, Any, Optional
from .base import BaseResource


class CollectionsResource(BaseResource):
    """
    Resource for managing generic collections.
    Generic collections are custom collections created by administrators.
    """

    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "collections"


class CollectionItemsResource(BaseResource):
    """
    Resource for managing items within generic collections.
    """

    def __init__(self, client, collection_id: Optional[int] = None):
        super().__init__(client)
        self.collection_id = collection_id
        self.resource_name = "items"

    def list(
        self,
        collection_id: Optional[int] = None,
        page: Optional[int] = None,
        meta: Optional[bool] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """
        List items in a collection.

        Args:
            collection_id: ID of the collection (uses instance collection_id if not provided)
            page: Page number for pagination
            meta: Include metadata in response
            **kwargs: Additional filter parameters

        Returns:
            List of collection items
        """
        from ..utils import build_query_params

        coll_id = collection_id or self.collection_id
        if not coll_id:
            raise ValueError("collection_id is required")

        params = build_query_params(
            page=page,
            meta='true' if meta else None,
            **kwargs
        )

        endpoint = self._get_endpoint_path(f"collections/{coll_id}/items")
        response = self.client.get(endpoint, params=params)
        return response.json()

    def get(self, item_id: int, collection_id: Optional[int] = None) -> Dict[str, Any]:
        """
        Get a specific item from a collection.

        Args:
            item_id: ID of the item
            collection_id: ID of the collection (uses instance collection_id if not provided)

        Returns:
            Collection item details
        """
        coll_id = collection_id or self.collection_id
        if not coll_id:
            raise ValueError("collection_id is required")

        endpoint = self._get_endpoint_path(f"collections/{coll_id}/items/{item_id}")
        response = self.client.get(endpoint)
        return response.json()

    def create(self, data: Dict[str, Any], collection_id: Optional[int] = None) -> Dict[str, Any]:
        """
        Create a new item in a collection.

        Args:
            data: Item data
            collection_id: ID of the collection (uses instance collection_id if not provided)

        Returns:
            Created item details
        """
        coll_id = collection_id or self.collection_id
        if not coll_id:
            raise ValueError("collection_id is required")

        endpoint = self._get_endpoint_path(f"collections/{coll_id}/items")
        response = self.client.post(endpoint, json=data)
        return response.json()

    def update(
        self,
        item_id: int,
        data: Dict[str, Any],
        collection_id: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Update an item in a collection.

        Args:
            item_id: ID of the item
            data: Updated item data
            collection_id: ID of the collection (uses instance collection_id if not provided)

        Returns:
            Updated item details
        """
        coll_id = collection_id or self.collection_id
        if not coll_id:
            raise ValueError("collection_id is required")

        endpoint = self._get_endpoint_path(f"collections/{coll_id}/items/{item_id}")
        response = self.client.put(endpoint, json=data)
        return response.json()

    def delete(self, item_id: int, collection_id: Optional[int] = None) -> bool:
        """
        Delete an item from a collection.

        Args:
            item_id: ID of the item
            collection_id: ID of the collection (uses instance collection_id if not provided)

        Returns:
            True if deletion was successful
        """
        coll_id = collection_id or self.collection_id
        if not coll_id:
            raise ValueError("collection_id is required")

        endpoint = self._get_endpoint_path(f"collections/{coll_id}/items/{item_id}")
        response = self.client.delete(endpoint)
        return response.ok
