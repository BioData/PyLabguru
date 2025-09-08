from typing import Dict, Any, Optional
from .base import BaseResource


class PrimersResource(BaseResource):
    """Resource for managing PCR primers."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "primers"