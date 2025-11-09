from typing import Dict, Any, Optional, List
from .base import BaseResource


class ExperimentsResource(BaseResource):
    """Resource for managing experiments."""

    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "experiments"

    def list_v2(
        self,
        page: Optional[int] = None,
        meta: Optional[bool] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """
        List experiments using the V2 API endpoint (stable version).
        V1 endpoint is deprecated as of version 6.29.

        Args:
            page: Page number for pagination
            meta: Include metadata in response
            **kwargs: Additional filter parameters

        Returns:
            List of experiments with optional metadata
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

    def copy_section(
        self,
        section_id: int,
        target_experiment_ids: List[int],
        options: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Copy a section to one or more experiments using V2 API.

        Args:
            section_id: ID of the section to copy
            target_experiment_ids: List of experiment IDs to copy section to
            options: Optional parameters for the copy operation

        Returns:
            Response from the API
        """
        endpoint = "/api/v2/experiments/copy_section"
        data = {
            "section_id": section_id,
            "target_experiment_ids": target_experiment_ids,
            **(options or {})
        }
        response = self.client.post(endpoint, json=data)
        return response.json()