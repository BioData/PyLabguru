from typing import Dict, Any, Optional
from .base import BaseResource


class OrganismsResource(BaseResource):
    """Resource for managing biocollections organisms."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "organisms"