from typing import Dict, Any, Optional
from .base import BaseResource


class DocumentsResource(BaseResource):
    """Resource for managing documents."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "documents"