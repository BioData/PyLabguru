from typing import Dict, Any, Optional
from .base import BaseResource


class RodentCagesResource(BaseResource):
    """Resource for managing rodent cages."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "rodent_cages"