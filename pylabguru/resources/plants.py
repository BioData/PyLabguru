from typing import Dict, Any, Optional
from .base import BaseResource


class PlantsResource(BaseResource):
    """Resource for managing plant specimens."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "plants"