from typing import Dict, Any, Optional
from .base import BaseResource


class PlatesResource(BaseResource):
    """Resource for managing culture plates."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "plates"