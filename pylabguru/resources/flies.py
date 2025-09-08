from typing import Dict, Any, Optional
from .base import BaseResource


class FliesResource(BaseResource):
    """Resource for managing Drosophila specimens."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "flies"