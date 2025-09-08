from typing import Dict, Any, Optional
from .base import BaseResource


class BoxesResource(BaseResource):
    """Resource for managing storage boxes."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "boxes"