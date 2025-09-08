from typing import Dict, Any, Optional
from .base import BaseResource


class MessagesResource(BaseResource):
    """Resource for managing system messages."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "messages"