"""
Test script to verify that all components work correctly
"""
import cv2
import mediapipe as mp
import pyautogui
import numpy as np

def test_imports():
    """Test that all required libraries can be imported"""
    print("Testing library imports...")
    
    try:
        import cv2
        print("✓ OpenCV imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import OpenCV: {e}")
        return False
        
    try:
        import mediapipe as mp
        print("✓ MediaPipe imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import MediaPipe: {e}")
        return False
        
    try:
        import pyautogui
        print("✓ PyAutoGUI imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import PyAutoGUI: {e}")
        return False
        
    try:
        import numpy as np
        print("✓ NumPy imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import NumPy: {e}")
        return False
        
    return True

def test_camera():
    """Test camera access"""
    print("\nTesting camera access...")
    
    try:
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("✗ Could not open camera")
            return False
            
        ret, frame = cap.read()
        if not ret:
            print("✗ Could not read frame from camera")
            cap.release()
            return False
            
        print("✓ Camera access successful")
        cap.release()
        return True
    except Exception as e:
        print(f"✗ Camera test failed: {e}")
        return False

def test_screen_info():
    """Test screen information access"""
    print("\nTesting screen information access...")
    
    try:
        screen_width, screen_height = pyautogui.size()
        print(f"✓ Screen size: {screen_width}x{screen_height}")
        return True
    except Exception as e:
        print(f"✗ Screen info test failed: {e}")
        return False

def test_mediapipe_hands():
    """Test MediaPipe Hands solution"""
    print("\nTesting MediaPipe Hands solution...")
    
    try:
        mp_hands = mp.solutions.hands
        hands = mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.7
        )
        print("✓ MediaPipe Hands initialized successfully")
        del hands
        return True
    except Exception as e:
        print(f"✗ MediaPipe Hands test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("Hand Gesture Mouse Control - Component Tests")
    print("=" * 50)
    
    all_passed = True
    
    all_passed &= test_imports()
    all_passed &= test_camera()
    all_passed &= test_screen_info()
    all_passed &= test_mediapipe_hands()
    
    print("\n" + "=" * 50)
    if all_passed:
        print("All tests passed! The application should work correctly.")
    else:
        print("Some tests failed. Please check the errors above.")
    
    return all_passed

if __name__ == "__main__":
    main()