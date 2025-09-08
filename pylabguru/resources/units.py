from typing import Dict, Any, Optional
from .base import BaseResource


class UnitsResource(BaseResource):
    """Resource for managing unit measurements."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "units"