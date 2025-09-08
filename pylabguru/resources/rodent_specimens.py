from typing import Dict, Any, Optional
from .base import BaseResource


class RodentSpecimensResource(BaseResource):
    """Resource for managing rodent specimens."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "rodent_specimens"