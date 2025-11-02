import cv2
import mediapipe as mp
from hand_tracker import HandTracker
from gesture_recognizer import GestureRecognizer
from mouse_controller import MouseController
import time
import sys

def main():
    try:
        # Initialize components
        hand_tracker = HandTracker()
        gesture_recognizer = GestureRecognizer()
        mouse_controller = MouseController()
        
        # Get video capture
        cap = cv2.VideoCapture(0)
        
        # Check if camera opened successfully
        if not cap.isOpened():
            print("Error: Could not open camera. Please check if:")
            print("1. A camera is connected to your computer")
            print("2. No other application is using the camera")
            print("3. Camera permissions are granted to this application")
            return 1
        
        # Set camera resolution
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        
        # For FPS calculation
        prev_time = 0
        
        print("Hand Gesture Mouse Control")
        print("Move your index finger to move the mouse")
        print("Pinch thumb and index finger for left click")
        print("Pinch thumb and middle finger for right click")
        print("Make a fist for 1 second to show desktop")
        print("Press 'q' to quit")
        print("\nStarting camera... (This may take a few seconds)")
        
        while True:
            success, image = cap.read()
            if not success:
                print("Warning: Failed to read frame from camera.")
                continue
                
            # Flip the image horizontally for a mirror effect
            image = cv2.flip(image, 1)
            
            # Process the image and find hand landmarks
            image = hand_tracker.process_frame(image)
            
            # Get hand landmarks if hand is detected
            if hand_tracker.hand_landmarks:
                # Get finger positions
                finger_positions = hand_tracker.get_finger_positions()
                
                # Recognize gesture
                gesture = gesture_recognizer.detect_gesture(finger_positions)
                
                # Perform mouse action based on gesture
                mouse_controller.perform_action(gesture, finger_positions)
                
                # Display gesture information on screen
                cv2.putText(image, f"Gesture: {gesture}", (10, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                
                # Draw landmarks
                hand_tracker.draw_landmarks(image)
            
            # Calculate and display FPS
            curr_time = time.time()
            fps = 1 / (curr_time - prev_time) if (curr_time - prev_time) > 0 else 0
            prev_time = curr_time
            cv2.putText(image, f"FPS: {int(fps)}", (10, 70), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            # Display instructions
            cv2.putText(image, "Make fist to show desktop", (10, image.shape[0] - 50), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
            cv2.putText(image, "Press 'q' to quit", (10, image.shape[0] - 20), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
            
            # Show the image
            cv2.imshow('Hand Gesture Mouse Control', image)
            
            # Break loop on 'q' key press
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
    
    except KeyboardInterrupt:
        print("\\nProgram interrupted by user")
    except Exception as e:
        print(f"An error occurred: {e}")
        return 1
    finally:
        # Release resources
        try:
            cap.release()
        except:
            pass
        cv2.destroyAllWindows()
        print("Program ended.")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())