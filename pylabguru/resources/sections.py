from typing import Dict, Any, Optional, List
from .base import BaseResource


class SectionsResource(BaseResource):
    """
    Resource for managing sections (experiment procedures).
    In the UI, these are referred to as "experiment procedures".
    """

    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "sections"

    def sort(self, section_ids: List[int]) -> Dict[str, Any]:
        """
        Sort sections by providing an ordered list of section IDs.

        Args:
            section_ids: List of section IDs in desired order

        Returns:
            Response from the API
        """
        endpoint = self._get_endpoint_path("sections/sort")
        data = {"section_ids": section_ids}
        response = self.client.post(endpoint, json=data)
        return response.json()
