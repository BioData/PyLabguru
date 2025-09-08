from typing import Dict, Any, Optional
from .base import BaseResource


class MaintenanceTypesResource(BaseResource):
    """Resource for managing maintenance types."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "maintenance_types"