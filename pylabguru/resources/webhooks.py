from typing import Dict, Any, Optional
from .base import BaseResource


class WebhooksResource(BaseResource):
    """Resource for managing webhooks."""
    
    def __init__(self, client):
        super().__init__(client)
        self.resource_name = "webhooks"