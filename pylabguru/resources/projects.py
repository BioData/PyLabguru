from typing import Dict, Any, Optional
from .base import BaseResource


class ProjectsResource(BaseResource):
    """Resource for managing projects."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "projects"