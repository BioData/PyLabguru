from typing import Dict, Any, Optional, List
from .base import BaseResource


class ElementsResource(BaseResource):
    """
    Resource for managing elements (content containers within experiments,
    protocols, documents, and reports).
    """

    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "elements"

    def sort(self, element_ids: List[int]) -> Dict[str, Any]:
        """
        Sort elements by providing an ordered list of element IDs.

        Args:
            element_ids: List of element IDs in desired order

        Returns:
            Response from the API
        """
        endpoint = self._get_endpoint_path("elements/sort")
        data = {"element_ids": element_ids}
        response = self.client.post(endpoint, json=data)
        return response.json()
