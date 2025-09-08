from typing import Dict, Any, Optional
from .base import BaseResource


class CompoundsResource(BaseResource):
    """Resource for managing chemical compounds."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "compounds"