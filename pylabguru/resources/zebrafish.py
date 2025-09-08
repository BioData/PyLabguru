from typing import Dict, Any, Optional
from .base import BaseResource


class ZebrafishResource(BaseResource):
    """Resource for managing biocollections zebrafish."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "zebrafish"