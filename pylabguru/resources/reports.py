from typing import Dict, Any, Optional
from .base import BaseResource


class ReportsResource(BaseResource):
    """Resource for managing reports."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "reports"