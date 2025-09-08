from typing import Dict, Any, Optional
from .base import BaseResource


class SeedsResource(BaseResource):
    """Resource for managing seed biocollections."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "seeds"