from typing import Dict, Any, Optional
from .base import BaseResource


class MembersResource(BaseResource):
    """Resource for managing admin members."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "members"