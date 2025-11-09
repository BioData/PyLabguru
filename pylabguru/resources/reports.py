from typing import Dict, Any, Optional, List
from .base import BaseResource


class ReportsResource(BaseResource):
    """Resource for managing reports."""

    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "reports"

    def copy_section(
        self,
        section_id: int,
        target_report_ids: List[int],
        options: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Copy a section to one or more reports using V2 API.

        Args:
            section_id: ID of the section to copy
            target_report_ids: List of report IDs to copy section to
            options: Optional parameters for the copy operation

        Returns:
            Response from the API
        """
        endpoint = "/api/v2/reports/copy_section"
        data = {
            "section_id": section_id,
            "target_report_ids": target_report_ids,
            **(options or {})
        }
        response = self.client.post(endpoint, json=data)
        return response.json()