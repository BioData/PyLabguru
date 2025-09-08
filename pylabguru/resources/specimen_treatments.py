from typing import Dict, Any, Optional
from .base import BaseResource


class SpecimenTreatmentsResource(BaseResource):
    """Resource for managing biocollections specimen treatments."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "specimen_treatments"