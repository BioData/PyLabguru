from typing import Dict, Any, Optional
from .base import BaseResource


class DatasetsResource(BaseResource):
    """Resource for managing research datasets."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "datasets"