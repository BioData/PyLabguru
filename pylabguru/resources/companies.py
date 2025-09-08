from typing import Dict, Any, Optional
from .base import BaseResource


class CompaniesResource(BaseResource):
    """Resource for managing companies."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "companies"