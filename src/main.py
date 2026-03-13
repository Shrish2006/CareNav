"""
Main application for person and QR code detection.
This script initializes the camera, detectors, and runs the main processing loop.
"""

import cv2
import yaml
import time
import argparse
import numpy as np
from pathlib import Path
from typing import Dict, Any

from detector import create_detector
from qr_scanner import create_qr_scanner


def load_config(config_path: str) -> Dict[str, Any]:
    """
    Load configuration from YAML file.
    
    Args:
        config_path: Path to the YAML configuration file
        
    Returns:
        Dictionary containing configuration
    """
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)


def initialize_camera(config: Dict[str, Any]) -> cv2.VideoCapture:
    """
    Initialize the camera with the given configuration.
    
    Args:
        config: Camera configuration dictionary
        
    Returns:
        Initialized VideoCapture object
    """
    cap = cv2.VideoCapture(config['device_id'])
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, config['width'])
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config['height'])
    cap.set(cv2.CAP_PROP_FPS, config['fps'])
    return cap


def process_frame(frame: np.ndarray, 
                 detector: Any,
                 qr_scanner: Any,
                 config: Dict[str, Any]) -> np.ndarray:
    """
    Process a single frame for person and QR code detection.
    
    Args:
        frame: Input frame
        detector: Person detector instance
        qr_scanner: QR scanner instance
        config: Configuration dictionary
        
    Returns:
        Processed frame with detections drawn
    """
    # Detect people
    detected, boxes = detector.detect(frame)
    if detected:
        frame = detector.draw_boxes(
            frame, 
            boxes,
            color=config['bounding_box']['color'],
            thickness=config['bounding_box']['thickness']
        )
    
    # Detect QR codes
    qr_codes = qr_scanner.detect(frame)
    if qr_codes and config['qr_code']['enabled']:
        frame = qr_scanner.draw_boxes(
            frame,
            qr_codes,
            color=(255, 0, 0),  # Blue for QR codes
            thickness=2
        )
        
        # Print QR code data to console
        for qr in qr_codes:
            print(f"QR Code detected: {qr['data']}")
    
    return frame


def main():
    # Parse command line arguments
    parser = argparse.ArgumentParser(description='Person and QR Code Detection')
    parser.add_argument('--config', type=str, default='config/config.yaml',
                       help='Path to configuration file')
    args = parser.parse_args()
    
    # Load configuration
    config = load_config(args.config)
    
    # Initialize components
    cap = initialize_camera(config['camera'])
    detector = create_detector(config['detection'])
    qr_scanner = create_qr_scanner()
    
    # FPS calculation
    prev_time = 0
    fps = 0
    
    try:
        while True:
            # Read frame
            ret, frame = cap.read()
            if not ret:
                print("Failed to grab frame")
                break
            
            # Process frame
            frame = process_frame(frame, detector, qr_scanner, config)
            
            # Calculate FPS
            current_time = time.time()
            fps = 1 / (current_time - prev_time)
            prev_time = current_time
            
            # Display FPS
            if config['display']['show_fps']:
                cv2.putText(frame, f'FPS: {int(fps)}', (10, 30), 
                          cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            
            cv2.imshow(config['display']['window_name'], frame)
            
            # Break the loop on 'q' key or ESC
            if cv2.waitKey(1) & 0xFF in [ord('q'), config['display']['exit_key']]:
                break
                
    except KeyboardInterrupt:
        print("\nShutting down...")
    finally:
        
        cap.release()
        detector.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
