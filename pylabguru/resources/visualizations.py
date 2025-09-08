from typing import Dict, Any, Optional
from .base import BaseResource


class VisualizationsResource(BaseResource):
    """Resource for managing data visualizations."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "visualizations"