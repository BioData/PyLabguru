from dataclasses import dataclass
from typing import Optional, Any, Dict


@dataclass
class AuthCredentials:
    """Authentication credentials for API access."""
    login: str
    password: str
    account_id: Optional[int] = None


@dataclass
class CreateRequest:
    """Base class for create requests."""
    item: Dict[str, Any]


@dataclass
class UpdateRequest:
    """Base class for update requests."""  
    item: Dict[str, Any]


@dataclass
class ListParams:
    """Common parameters for list operations."""
    page: Optional[int] = None
    meta: Optional[bool] = None