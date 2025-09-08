from typing import Dict, Any, Optional
from .base import BaseResource


class AntibodiesResource(BaseResource):
    """Resource for managing antibodies."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "antibodies"