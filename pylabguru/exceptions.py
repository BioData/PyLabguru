class LabguruError(Exception):
    """Base exception for Labguru SDK."""
    pass


class AuthenticationError(LabguruError):
    """Authentication related errors."""
    pass


class APIError(LabguruError):
    """API request errors."""
    
    def __init__(self, message, status_code=None, response=None):
        super().__init__(message)
        self.status_code = status_code
        self.response = response


class ValidationError(LabguruError):
    """Request validation errors."""
    pass


class NotFoundError(APIError):
    """Resource not found errors."""
    pass


class RateLimitError(APIError):
    """Rate limit exceeded errors."""
    pass