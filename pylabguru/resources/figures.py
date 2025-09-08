from typing import Dict, Any, Optional
from .base import BaseResource


class FiguresResource(BaseResource):
    """Resource for managing project figures."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "figures"