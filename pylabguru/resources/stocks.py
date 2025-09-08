from typing import Dict, Any, Optional
from .base import BaseResource


class StocksResource(BaseResource):
    """Resource for managing stocks."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "stocks"
    
    def get_by_barcode(self, barcode: str) -> Dict[str, Any]:
        """Get stock by barcode."""
        endpoint = self._get_endpoint_path(f"stocks/get_stocks_by_barcode")
        params = {"barcode": barcode}
        response = self.client.get(endpoint, params=params)
        return response.json()