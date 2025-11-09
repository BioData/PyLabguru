from typing import Dict, Any, Optional
from .base import BaseResource


class MeasurementsResource(BaseResource):
    """Resource for submitting measurement data from connected equipment."""

    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "measurements"

    def submit(self, experiment_id: int, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Submit measurement data from connected equipment to a specific experiment.

        Args:
            experiment_id: ID of the experiment to submit measurements to
            data: Measurement data to submit

        Returns:
            Response from the API
        """
        endpoint = self._get_endpoint_path(self.resource_name)
        payload = {
            "experiment_id": experiment_id,
            **data
        }
        response = self.client.post(endpoint, json=payload)
        return response.json()
