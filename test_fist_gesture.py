"""
Test script to verify fist gesture detection
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__)))

from gesture_recognizer import GestureRecognizer
import time

def test_fist_gesture():
    """Test fist gesture detection"""
    print("Testing fist gesture detection...")
    
    # Create gesture recognizer
    recognizer = GestureRecognizer()
    
    # Simulate finger positions for a fist (all fingers close to thumb)
    fist_positions = {
        'thumb': (0.5, 0.5, 0.0),
        'index': (0.51, 0.51, 0.01),
        'middle': (0.49, 0.52, 0.01),
        'ring': (0.48, 0.51, 0.01),
        'pinky': (0.47, 0.50, 0.01)
    }
    
    # Simulate finger positions for an open hand
    open_positions = {
        'thumb': (0.5, 0.5, 0.0),
        'index': (0.7, 0.3, 0.0),
        'middle': (0.7, 0.4, 0.0),
        'ring': (0.7, 0.5, 0.0),
        'pinky': (0.7, 0.6, 0.0)
    }
    
    print("Testing open hand position...")
    gesture = recognizer.detect_gesture(open_positions)
    print(f"Detected gesture: {gesture}")
    
    print("Testing fist position...")
    # Test multiple times to simulate holding the fist
    for i in range(12):  # Test for more than 1 second
        gesture = recognizer.detect_gesture(fist_positions)
        print(f"Detected gesture: {gesture}")
        time.sleep(0.1)  # Simulate frame delay
    
    print("Testing return to open hand...")
    gesture = recognizer.detect_gesture(open_positions)
    print(f"Detected gesture: {gesture}")
    
    print("Fist gesture detection test completed!")

if __name__ == "__main__":
    test_fist_gesture()