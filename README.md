# Person and QR Code Detection with OpenCV

A real-time application that detects people and QR codes using your webcam, built with OpenCV, MediaPipe, and PyZBar.

## Features

- 👥 Real-time person detection using MediaPipe
- 📱 QR code detection and decoding
- 🎥 Smooth webcam integration with configurable settings
- 🖥️ Clean and informative display with FPS counter
- ⚙️ Easy configuration via YAML file

## Prerequisites

- Python 3.7+
- Webcam
- pip (Python package manager)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/opencv-person-qr-detector.git
   cd opencv-person-qr-detector
   ```

2. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Configure the application by editing `config/config.yaml` if needed.

2. Run the application:
   ```bash
   python -m src.main
   ```

3. Use the following controls:
   - Press `q` or `ESC` to quit the application

## Configuration

Modify `config/config.yaml` to adjust:
- Camera settings (resolution, FPS)
- Detection confidence thresholds
- Display preferences
- QR code scanning behavior

Example configuration:
```yaml
camera:
  device_id: 0
  width: 1280
  height: 720
  fps: 30

detection:
  min_detection_confidence: 0.5
  min_tracking_confidence: 0.5

# ... other settings
```

## Project Structure

```
opencv-person-qr-detector/
├── config/
│   └── config.yaml      # Configuration file
├── src/
│   ├── __init__.py     # Package initialization
│   ├── detector.py     # Person detection logic
│   ├── qr_scanner.py   # QR code detection
│   └── main.py         # Main application
├── requirements.txt    # Dependencies
└── README.md          # This file
```

## Troubleshooting

- **Webcam not working**: Make sure no other application is using the webcam.
- **Low FPS**: Try reducing the camera resolution in `config.yaml`.
- **Dependency issues**: Make sure all packages are installed correctly using `pip install -r requirements.txt`.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- [OpenCV](https://opencv.org/) for computer vision
- [MediaPipe](https://mediapipe.dev/) for person detection
- [PyZBar](https://github.com/NaturalHistoryMuseum/pyzbar/) for QR code scanning
