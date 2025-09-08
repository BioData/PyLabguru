from typing import Dict, Any, Optional
from .base import BaseResource


class SopsResource(BaseResource):
    """Resource for managing standard operating procedures."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "sops"