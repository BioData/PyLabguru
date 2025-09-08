from typing import Dict, Any, Optional, List, Union
from ..utils import build_query_params, paginate_params


class BaseResource:
    """Base class for API resources."""
    
    def __init__(self, client):
        self.client = client
        self.base_path = "/api/v1"
    
    def _get_endpoint_path(self, resource_path: str) -> str:
        """Build full endpoint path."""
        return f"{self.base_path}/{resource_path}"
    
    def list(
        self,
        page: Optional[int] = None,
        meta: Optional[bool] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """List resources with optional pagination and filters."""
        params = build_query_params(
            page=page,
            meta='true' if meta else None,
            **kwargs
        )
        
        response = self.client.get(self._get_endpoint_path(self.resource_name), params=params)
        return response.json()
    
    def get(self, resource_id: Union[int, str]) -> Dict[str, Any]:
        """Get a specific resource by ID."""
        endpoint = self._get_endpoint_path(f"{self.resource_name}/{resource_id}")
        response = self.client.get(endpoint)
        return response.json()
    
    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new resource."""
        endpoint = self._get_endpoint_path(self.resource_name)
        response = self.client.post(endpoint, json=data)
        return response.json()
    
    def update(self, resource_id: Union[int, str], data: Dict[str, Any]) -> Dict[str, Any]:
        """Update an existing resource."""
        endpoint = self._get_endpoint_path(f"{self.resource_name}/{resource_id}")
        response = self.client.put(endpoint, json=data)
        return response.json()
    
    def delete(self, resource_id: Union[int, str]) -> bool:
        """Delete a resource."""
        endpoint = self._get_endpoint_path(f"{self.resource_name}/{resource_id}")
        response = self.client.delete(endpoint)
        return response.ok