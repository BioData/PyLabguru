from typing import Dict, Any, Optional
from .base import BaseResource


class RecipesResource(BaseResource):
    """Resource for managing knowledgebase recipes."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "recipes"