from typing import Dict, Any, Optional
from .base import BaseResource


class YeastsResource(BaseResource):
    """Resource for managing yeast biocollections."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "yeasts"