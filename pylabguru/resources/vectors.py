from typing import Dict, Any, Optional
from .base import BaseResource


class VectorsResource(BaseResource):
    """Resource for managing vector sequences."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "vectors"