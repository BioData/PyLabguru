from typing import Dict, Any, Optional
from .base import BaseResource


class ProteinsResource(BaseResource):
    """Resource for managing protein sequences."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "proteins"