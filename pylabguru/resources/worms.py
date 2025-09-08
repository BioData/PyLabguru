from typing import Dict, Any, Optional
from .base import BaseResource


class WormsResource(BaseResource):
    """Resource for managing worm biocollections."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "worms"