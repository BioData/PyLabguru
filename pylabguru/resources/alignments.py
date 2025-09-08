from typing import Dict, Any, Optional
from .base import BaseResource


class AlignmentsResource(BaseResource):
    """Resource for managing sequence alignments."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "alignments"