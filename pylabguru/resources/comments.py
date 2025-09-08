from typing import Dict, Any, Optional
from .base import BaseResource


class CommentsResource(BaseResource):
    """Resource for managing comments system."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "comments"