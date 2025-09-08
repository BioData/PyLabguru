from typing import Dict, Any, Optional
from .base import BaseResource


class MaterialsResource(BaseResource):
    """Resource for managing laboratory materials."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "materials"