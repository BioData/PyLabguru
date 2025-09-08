from typing import Dict, Any, Optional
from .base import BaseResource


class StoragesResource(BaseResource):
    """Resource for managing system storage locations."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "storages"