"""Custom exceptions for o-s-a-autonomous"""


class OSAAutonomousError(Exception):
    """Base exception for o-s-a-autonomous"""
    pass


class ConfigurationError(OSAAutonomousError):
    """Raised when configuration is invalid"""
    pass


class ValidationError(OSAAutonomousError):
    """Raised when validation fails"""
    pass
