from typing import Dict, Any, Optional
from .base import BaseResource


class RodentStrainsResource(BaseResource):
    """Resource for managing rodent strains."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "rodent_strains"