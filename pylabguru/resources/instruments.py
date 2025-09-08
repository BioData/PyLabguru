from typing import Dict, Any, Optional
from .base import BaseResource


class InstrumentsResource(BaseResource):
    """Resource for managing laboratory instruments."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "instruments"