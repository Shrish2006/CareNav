"""
Person detection module using MediaPipe.
Handles the detection of people in video frames and drawing bounding boxes.
"""

import cv2
import mediapipe as mp
from typing import Tuple, List, Optional
import numpy as np

class PersonDetector:
    """
    A class to detect people in video frames using MediaPipe Pose.
    """
    
    def __init__(self, 
                 min_detection_confidence: float = 0.5,
                 min_tracking_confidence: float = 0.5):
        """
        Initialize the person detector with MediaPipe Pose.
        
        Args:
            min_detection_confidence: Minimum confidence value for detection
            min_tracking_confidence: Minimum confidence value for tracking
        """
        self.mp_pose = mp.solutions.pose
        self.mp_drawing = mp.solutions.drawing_utils
        
        # Initialize MediaPipe Pose
        self.pose = self.mp_pose.Pose(
            static_image_mode=False,
            model_complexity=1,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence
        )
    
    def detect(self, frame: np.ndarray) -> Tuple[bool, List[Tuple[int, int, int, int]]]:
        """
        Detect people in the given frame.
        
        Args:
            frame: Input BGR image (numpy array)
            
        Returns:
            tuple: (detected: bool, bounding_boxes: List[Tuple[x, y, w, h]])
        """
        # Convert the BGR image to RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Process the frame and get pose landmarks
        results = self.pose.process(rgb_frame)
        
        bounding_boxes = []
        
        if results.pose_landmarks:
            # Get all landmarks
            landmarks = results.pose_landmarks.landmark
            
            # Find the bounding box that contains all landmarks
            h, w = frame.shape[:2]
            x_coords = [lm.x * w for lm in landmarks]
            y_coords = [lm.y * h for lm in landmarks]
            
            x_min, x_max = min(x_coords), max(x_coords)
            y_min, y_max = min(y_coords), max(y_coords)
            
            # Convert to integers and add some padding
            padding = 10  # pixels
            x = max(0, int(x_min) - padding)
            y = max(0, int(y_min) - padding)
            width = min(w - x, int(x_max - x_min) + 2 * padding)
            height = min(h - y, int(y_max - y_min) + 2 * padding)
            
            bounding_boxes.append((x, y, width, height))
        
        return len(bounding_boxes) > 0, bounding_boxes
    
    def draw_boxes(self, 
                  frame: np.ndarray, 
                  boxes: List[Tuple[int, int, int, int]],
                  color: Tuple[int, int, int] = (0, 255, 0),
                  thickness: int = 2) -> np.ndarray:
        """
        Draw bounding boxes on the frame.
        
        Args:
            frame: Input BGR image
            boxes: List of bounding boxes as (x, y, w, h)
            color: BGR color tuple
            thickness: Line thickness
            
        Returns:
            Frame with drawn boxes
        """
        for (x, y, w, h) in boxes:
            cv2.rectangle(frame, (x, y), (x + w, y + h), color, thickness)
        return frame
    
    def release(self):
        """Release resources."""
        self.pose.close()


def create_detector(config: dict) -> PersonDetector:
    """
    Create a PersonDetector instance from configuration.
    
    Args:
        config: Dictionary containing detector configuration
        
    Returns:
        Initialized PersonDetector instance
    """
    return PersonDetector(
        min_detection_confidence=config['min_detection_confidence'],
        min_tracking_confidence=config['min_tracking_confidence']
    )
