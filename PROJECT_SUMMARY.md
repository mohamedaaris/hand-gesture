# Hand Gesture Mouse Control - Project Summary

## Overview
This project implements a complete Python application that allows users to control their computer's mouse using hand gestures detected from a webcam. The system uses computer vision techniques to track hand movements and translate them into mouse actions.

## Features Implemented

### Core Functionality
- **Mouse Movement**: Move the cursor by moving your index finger
- **Left Click**: Pinch thumb and index finger together
- **Drag & Drop**: 
  - Start dragging by maintaining the pinch
  - Move the mouse while dragging
  - Release the pinch to drop
- **Right Click**: Pinch thumb and middle finger together
- **Show Desktop**: Make a fist and hold for 1 second
- **Exit**: Press 'Q' key to quit the application

### Technical Features
- Real-time hand tracking using MediaPipe
- Gesture recognition based on finger landmark distances
- Smooth mouse movement with exponential smoothing
- Visual feedback showing hand landmarks and detected gestures
- Frame rate optimization for responsive performance

## Project Structure

```
gesture_control/
├── main.py                 # Application entry point
├── hand_tracker.py         # Hand detection and landmark tracking
├── gesture_recognizer.py   # Gesture detection logic
├── mouse_controller.py     # Mouse control operations
├── utils/
│   └── smoothing.py        # Movement smoothing algorithms
├── requirements.txt        # Python dependencies
├── README.md              # User documentation
└── test_components.py     # Component testing script
```

## Technologies Used

### Libraries
- **MediaPipe**: For real-time hand tracking and landmark detection
- **OpenCV**: For camera access and image processing
- **PyAutoGUI**: For cross-platform mouse control
- **NumPy**: For numerical operations and coordinate transformations

### Algorithms
- **Exponential Smoothing**: To reduce jitter in mouse movements
- **Euclidean Distance Calculation**: To detect pinch gestures
- **Coordinate Mapping**: To translate camera coordinates to screen coordinates

## How It Works

1. **Hand Detection**: 
   - The webcam captures video frames
   - MediaPipe processes each frame to detect hand landmarks
   - 21 landmarks per hand are identified (finger tips, joints, palm)

2. **Gesture Recognition**:
   - Calculates distances between finger landmarks
   - Detects pinch gestures when thumb and finger tips are close
   - Tracks gesture duration to differentiate clicks from drags

3. **Mouse Control**:
   - Maps index finger position to screen coordinates
   - Applies smoothing to reduce jitter
   - Performs mouse actions based on detected gestures

## Performance Optimizations

- **Frame Rate Management**: Limits processing to maintain responsive performance
- **Resource Cleanup**: Properly releases camera and window resources
- **Error Handling**: Gracefully handles camera and system errors
- **Memory Efficiency**: Reuses objects and avoids unnecessary allocations

## Usage Instructions

1. **Setup**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run**:
   ```bash
   python main.py
   ```

3. **Gestures**:
   - Move index finger: Control mouse cursor
   - Pinch thumb+index: Left click / Start drag
   - Release pinch: Drop (end drag)
   - Pinch thumb+middle: Right click
   - Make fist for 1 second: Show desktop
   - Press 'Q': Quit application

## Testing

A comprehensive test script ([test_components.py](test_components.py)) verifies:
- Library imports
- Camera access
- Screen information retrieval
- MediaPipe initialization

## Future Enhancements

Potential improvements that could be added:
- Multi-hand support for more complex gestures
- Calibration procedure for different hand sizes
- Additional gestures (scrolling, double-click)
- On-screen gesture visualization
- Configuration options for sensitivity and thresholds

## Conclusion

This project successfully demonstrates how computer vision and gesture recognition can be used to create intuitive human-computer interaction systems. The modular design makes it easy to extend with additional gestures or features.