import requests
from typing import Dict, Any, Optional, Union
from urllib.parse import urljoin

from .auth import TokenAuth
from .exceptions import APIError, NotFoundError, ValidationError, RateLimitError
from .resources.antibodies import AntibodiesResource
from .resources.experiments import ExperimentsResource
from .resources.protocols import ProtocolsResource
from .resources.stocks import StocksResource
from .resources.projects import ProjectsResource


class LabguruClient:
    """Main client for interacting with the Labguru API."""
    
    def __init__(self, base_url: str, email: str, password: str, timeout: int = 30):
        """
        Initialize the Labguru client.
        
        Args:
            base_url: Base URL for the Labguru API
            email: User email for authentication
            password: User password for authentication
            timeout: Request timeout in seconds
        """
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
        self.auth = TokenAuth(base_url, email, password)
        
        # Initialize resource endpoints
        self.antibodies = AntibodiesResource(self)
        self.experiments = ExperimentsResource(self)
        self.protocols = ProtocolsResource(self)
        self.stocks = StocksResource(self)
        self.projects = ProjectsResource(self)
    
    def _make_request(
        self,
        method: str,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        data: Optional[Dict[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None
    ) -> requests.Response:
        """Make an authenticated HTTP request."""
        url = urljoin(f"{self.base_url}/", endpoint.lstrip('/'))
        
        # Prepare headers
        request_headers = {'Content-Type': 'application/json'}
        if headers:
            request_headers.update(headers)
        
        # Add token to params if not in headers
        if params is None:
            params = {}
        if 'token' not in params and 'Authorization' not in request_headers:
            params['token'] = self.auth.get_token()
        
        try:
            response = requests.request(
                method=method,
                url=url,
                params=params,
                data=data,
                json=json,
                headers=request_headers,
                timeout=self.timeout
            )
            
            # Handle specific HTTP status codes
            if response.status_code == 401:
                # Try re-authentication once
                self.auth.clear_token()
                params['token'] = self.auth.get_token()
                response = requests.request(
                    method=method,
                    url=url,
                    params=params,
                    data=data,
                    json=json,
                    headers=request_headers,
                    timeout=self.timeout
                )
            
            if response.status_code == 404:
                raise NotFoundError("Resource not found", response.status_code, response)
            elif response.status_code == 422:
                raise ValidationError("Invalid request", response.status_code, response)
            elif response.status_code == 429:
                raise RateLimitError("Rate limit exceeded", response.status_code, response)
            elif not response.ok:
                raise APIError(f"API request failed: {response.status_code}", response.status_code, response)
            
            return response
            
        except requests.RequestException as e:
            raise APIError(f"Request failed: {str(e)}")
    
    def get(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> requests.Response:
        """Make a GET request."""
        return self._make_request('GET', endpoint, params=params)
    
    def post(self, endpoint: str, json: Optional[Dict[str, Any]] = None, params: Optional[Dict[str, Any]] = None) -> requests.Response:
        """Make a POST request."""
        return self._make_request('POST', endpoint, params=params, json=json)
    
    def put(self, endpoint: str, json: Optional[Dict[str, Any]] = None, params: Optional[Dict[str, Any]] = None) -> requests.Response:
        """Make a PUT request."""
        return self._make_request('PUT', endpoint, params=params, json=json)
    
    def patch(self, endpoint: str, json: Optional[Dict[str, Any]] = None, params: Optional[Dict[str, Any]] = None) -> requests.Response:
        """Make a PATCH request."""
        return self._make_request('PATCH', endpoint, params=params, json=json)
    
    def delete(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> requests.Response:
        """Make a DELETE request."""
        return self._make_request('DELETE', endpoint, params=params)