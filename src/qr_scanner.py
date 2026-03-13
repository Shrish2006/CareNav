"""
QR Code detection and decoding module.
Handles the detection of QR codes in video frames and extracts their content.
"""

import cv2
import numpy as np
from pyzbar import pyzbar
from typing import List, Dict, Tuple, Optional

class QRScanner:
    """
    A class to detect and decode QR codes in video frames.
    """
    
    def __init__(self):
        """Initialize the QR code scanner."""
        # No initialization needed for pyzbar
        pass
    
    def detect(self, frame: np.ndarray) -> List[Dict]:
        """
        Detect and decode QR codes in the given frame.
        
        Args:
            frame: Input BGR image (numpy array)
            
        Returns:
            List of dictionaries containing QR code data and bounding box coordinates
            Format: [
                {
                    'data': str,  # Decoded data
                    'points': [(x1,y1), (x2,y2), ...],  # Polygon points
                    'rect': (x, y, w, h)  # Bounding rectangle
                },
                ...
            ]
        """
        # Convert to grayscale for better detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect and decode QR codes
        decoded_objects = pyzbar.decode(gray)
        
        results = []
        for obj in decoded_objects:
            # Get the bounding box location
            points = obj.polygon
            if len(points) > 4:
                # If the points do not form a quad, find convex hull
                hull = cv2.convexHull(np.array([point for point in points], dtype=np.float32))
                points = hull.astype(int).squeeze()
            else:
                points = np.array(points, dtype=np.int32)
            
            # Get the bounding rectangle
            x, y, w, h = cv2.boundingRect(points)
            
            results.append({
                'data': obj.data.decode('utf-8'),
                'points': points,
                'rect': (x, y, w, h),
                'type': obj.type
            })
        
        return results
    
    def draw_boxes(self, 
                  frame: np.ndarray, 
                  qr_codes: List[Dict],
                  color: Tuple[int, int, int] = (255, 0, 0),
                  thickness: int = 2) -> np.ndarray:
        """
        Draw QR code bounding boxes and data on the frame.
        
        Args:
            frame: Input BGR image
            qr_codes: List of QR code detections from detect()
            color: BGR color tuple
            thickness: Line thickness
            
        Returns:
            Frame with drawn boxes and data
        """
        for qr in qr_codes:
            points = qr['points']
            
            # Draw the polygon around the QR code
            if len(points) > 2:  # Need at least 3 points to draw a polygon
                points = points.reshape((-1, 1, 2))
                cv2.polylines(frame, [points], True, color, thickness)
            
            # Draw the bounding rectangle
            x, y, w, h = qr['rect']
            cv2.rectangle(frame, (x, y), (x + w, y + h), color, thickness)
            
            # Put the decoded data
            cv2.putText(frame, qr['data'], (x, y - 10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, thickness)
        
        return frame


def create_qr_scanner() -> QRScanner:
    """
    Create a QRScanner instance.
    
    Returns:
        Initialized QRScanner instance
    """
    return QRScanner()
