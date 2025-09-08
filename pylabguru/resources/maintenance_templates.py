from typing import Dict, Any, Optional
from .base import BaseResource


class MaintenanceTemplatesResource(BaseResource):
    """Resource for managing maintenance templates."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "maintenance_templates"