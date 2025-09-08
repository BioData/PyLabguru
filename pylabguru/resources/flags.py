from typing import Dict, Any, Optional
from .base import BaseResource


class FlagsResource(BaseResource):
    """Resource for managing flagging system."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "flags"