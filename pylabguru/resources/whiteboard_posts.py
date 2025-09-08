from typing import Dict, Any, Optional
from .base import BaseResource


class WhiteboardPostsResource(BaseResource):
    """Resource for managing system whiteboard posts."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "whiteboard_posts"