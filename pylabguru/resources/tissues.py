from typing import Dict, Any, Optional
from .base import BaseResource


class TissuesResource(BaseResource):
    """Resource for managing tissue biocollections."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "tissues"