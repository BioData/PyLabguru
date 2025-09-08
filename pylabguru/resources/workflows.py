from typing import Dict, Any, Optional
from .base import BaseResource


class WorkflowsResource(BaseResource):
    """Resource for managing workflow automation."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "workflows"