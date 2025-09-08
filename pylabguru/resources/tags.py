from typing import Dict, Any, Optional
from .base import BaseResource


class TagsResource(BaseResource):
    """Resource for managing tagging system."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "tags"