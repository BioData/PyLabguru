from typing import Dict, Any, Optional
from .base import BaseResource


class PlasmidsResource(BaseResource):
    """Resource for managing plasmid vectors."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "plasmids"