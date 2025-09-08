from typing import Dict, Any, Optional
from .base import BaseResource


class FungiResource(BaseResource):
    """Resource for managing fungal specimens."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "fungi"