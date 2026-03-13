"""
OpenCV Person and QR Code Detection

This package provides functionality for detecting people and QR codes in video streams.
"""

__version__ = "0.1.0"

# Import key components for easier access
from .detector import create_detector, PersonDetector
from .qr_scanner import create_qr_scanner, QRScanner

__all__ = [
    'create_detector',
    'PersonDetector',
    'create_qr_scanner',
    'QRScanner',
]
