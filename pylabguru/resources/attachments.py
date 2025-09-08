from typing import Dict, Any, Optional
from .base import BaseResource


class AttachmentsResource(BaseResource):
    """Resource for managing file attachments."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "attachments"