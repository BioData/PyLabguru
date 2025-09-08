from typing import Dict, Any, Optional
from .base import BaseResource


class NotesResource(BaseResource):
    """Resource for managing notes."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "notes"