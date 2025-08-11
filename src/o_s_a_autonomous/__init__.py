"""
o-s-a-autonomous
===================

A powerful Python package extracted from OSA.
"""

__version__ = "0.1.0"
__author__ = "OSA Contributors"

from .core import OSAAutonomous
from .exceptions import OSAAutonomousError

__all__ = [
    "OSAAutonomous",
    "OSAAutonomousError",
]
