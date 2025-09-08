from typing import Dict, Any, Optional
from .base import BaseResource


class SequencesResource(BaseResource):
    """Resource for managing DNA/RNA sequences."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "sequences"