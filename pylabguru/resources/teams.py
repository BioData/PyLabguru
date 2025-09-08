from typing import Dict, Any, Optional
from .base import BaseResource


class TeamsResource(BaseResource):
    """Resource for managing teams."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "teams"