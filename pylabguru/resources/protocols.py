from typing import Dict, Any, Optional
from .base import BaseResource


class ProtocolsResource(BaseResource):
    """Resource for managing protocols."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "protocols"