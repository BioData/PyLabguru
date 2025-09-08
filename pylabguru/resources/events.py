from typing import Dict, Any, Optional
from .base import BaseResource


class EventsResource(BaseResource):
    """Resource for managing calendar/scheduling events."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "events"