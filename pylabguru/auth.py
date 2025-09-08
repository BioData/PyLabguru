import requests
from typing import Optional
from .exceptions import AuthenticationError


class TokenAuth:
    """Handles token-based authentication for Labguru API."""
    
    def __init__(self, base_url: str, email: str, password: str):
        self.base_url = base_url.rstrip('/')
        self.email = email
        self.password = password
        self._token: Optional[str] = None
    
    def authenticate(self) -> str:
        """Authenticate with email/password and get token."""
        if self._token:
            return self._token
        
        url = f"{self.base_url}/api/v1/sessions"
        data = {
            "login": self.email,
            "password": self.password
        }
        
        try:
            response = requests.post(url, json=data)
            response.raise_for_status()
            
            token_data = response.json()
            if 'token' in token_data:
                self._token = token_data['token']
                return self._token
            else:
                raise AuthenticationError("No token found in response")
                
        except requests.RequestException as e:
            raise AuthenticationError(f"Authentication failed: {str(e)}")
    
    def get_token(self) -> str:
        """Get current token, authenticate if needed."""
        if not self._token:
            return self.authenticate()
        return self._token
    
    def clear_token(self):
        """Clear stored token (for re-authentication)."""
        self._token = None