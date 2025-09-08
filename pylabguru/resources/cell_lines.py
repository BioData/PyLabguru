from typing import Dict, Any, Optional
from .base import BaseResource


class CellLinesResource(BaseResource):
    """Resource for managing cell line biocollections."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "cell_lines"