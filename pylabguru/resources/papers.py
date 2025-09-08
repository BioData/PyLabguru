from typing import Dict, Any, Optional
from .base import BaseResource


class PapersResource(BaseResource):
    """Resource for managing scientific papers."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "papers"