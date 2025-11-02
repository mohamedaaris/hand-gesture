# Hand Gesture Mouse Control

A Python application that allows you to control your computer's mouse using hand gestures detected from a webcam.

## Features

- Move the mouse cursor by moving your index finger
- Perform left-click by pinching thumb and index finger together
- Perform drag-and-drop by maintaining the pinch while moving
- Perform right-click by pinching thumb and middle finger
- Show desktop by making a fist for 1 second
- Smooth mouse movements with exponential smoothing
- Visual feedback showing detected hand landmarks and current gesture

## Requirements

- Python 3.7+
- A webcam or camera

## Installation

1. Clone or download this repository
2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage

Run the application with:
```
python main.py
```

### Gestures

- **Move Cursor**: Move your index finger in front of the camera
- **Left Click**: Pinch your thumb and index finger together
- **Drag & Drop**: 
  1. Pinch thumb and index finger to start dragging
  2. Move your hand while maintaining the pinch
  3. Release the pinch to drop
- **Right Click**: Pinch your thumb and middle finger together
- **Show Desktop**: Make a fist and hold for 1 second
- **Quit**: Press 'Q' key

## Project Structure

```
gesture_control/
├── main.py                 # Main application entry point
├── hand_tracker.py         # Hand detection and tracking
├── gesture_recognizer.py   # Gesture recognition logic
├── mouse_controller.py     # Mouse control operations
├── utils/
│   └── smoothing.py        # Exponential smoothing for mouse movement
└── requirements.txt        # Python package dependencies
```

## How It Works

1. **Hand Detection**: Uses MediaPipe to detect and track hand landmarks in real-time
2. **Gesture Recognition**: Analyzes distances between finger landmarks to identify gestures
3. **Mouse Control**: Maps finger positions to screen coordinates and performs mouse actions
4. **Smoothing**: Applies exponential smoothing to reduce jitter in mouse movements

## Troubleshooting

- If the camera doesn't open, ensure no other application is using it
- Make sure you have a working webcam connected
- Adjust lighting conditions for better hand detection
- If gestures aren't recognized properly, try adjusting the distance from the camera

## Libraries Used

- [MediaPipe](https://google.github.io/mediapipe/) - Hand tracking
- [OpenCV](https://opencv.org/) - Camera access and image processing
- [PyAutoGUI](https://pyautogui.readthedocs.io/) - Mouse control
- [NumPy](https://numpy.org/) - Numerical operations

## License

This project is open source and available under the MIT License.