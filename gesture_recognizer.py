import math


class GestureRecognizer:
    def __init__(self):
        # Distance threshold for pinch detection
        self.pinch_threshold = 0.05
        # Distance threshold for fist detection
        self.fist_threshold = 0.15
        # Time threshold for drag detection (in seconds)
        self.drag_threshold = 0.5
        # Time threshold for fist detection (in seconds)
        self.fist_threshold_time = 1.0
        # Store previous gesture and time for drag detection
        self.prev_gesture = None
        self.gesture_start_time = None
        self.fist_start_time = None
        
        # Add debounce to prevent rapid gesture switching
        self.last_gesture_time = 0
        self.gesture_debounce_time = 0.1  # 100ms debounce
        
    def calculate_distance(self, point1, point2):
        """Calculate Euclidean distance between two 3D points"""
        return math.sqrt(
            (point1[0] - point2[0])**2 + 
            (point1[1] - point2[1])**2 + 
            (point1[2] - point2[2])**2
        )
    
    def detect_gesture(self, finger_positions):
        """Detect gesture based on finger positions"""
        if not finger_positions:
            return "none"
            
        current_time = self.get_time()
        
        # Debounce gesture detection
        if current_time - self.last_gesture_time < self.gesture_debounce_time:
            return self.prev_gesture
            
        # Get thumb and finger tip positions
        thumb = finger_positions.get('thumb')
        index = finger_positions.get('index')
        middle = finger_positions.get('middle')
        ring = finger_positions.get('ring')
        pinky = finger_positions.get('pinky')
        
        if not thumb or not index or not middle or not ring or not pinky:
            return "none"
            
        # Calculate distances between thumb and all fingers
        thumb_index_dist = self.calculate_distance(thumb, index)
        thumb_middle_dist = self.calculate_distance(thumb, middle)
        thumb_ring_dist = self.calculate_distance(thumb, ring)
        thumb_pinky_dist = self.calculate_distance(thumb, pinky)
        
        # Check for fist gesture (all fingers closed)
        if (thumb_index_dist < self.fist_threshold and 
            thumb_middle_dist < self.fist_threshold and 
            thumb_ring_dist < self.fist_threshold and 
            thumb_pinky_dist < self.fist_threshold):
            
            # Check if fist has been held long enough
            if self.fist_start_time is None:
                self.fist_start_time = current_time
            
            if current_time - self.fist_start_time > self.fist_threshold_time:
                gesture = "show_desktop"
            else:
                gesture = "fist_detecting"
        else:
            # Reset fist timer
            self.fist_start_time = None
            
            # Detect pinch gestures
            if thumb_index_dist < self.pinch_threshold:
                # Check if this is a new pinch or continuation of existing one
                if self.prev_gesture == "left_click" or self.prev_gesture == "drag":
                    # Check if we've been pinching long enough for drag
                    if self.gesture_start_time and (current_time - self.gesture_start_time) > self.drag_threshold:
                        gesture = "drag"
                    else:
                        gesture = "left_click"
                else:
                    # New pinch gesture
                    gesture = "left_click"
                    self.gesture_start_time = current_time
            elif thumb_middle_dist < self.pinch_threshold:
                # Right click gesture
                gesture = "right_click"
                self.gesture_start_time = current_time
            else:
                # No pinch detected
                gesture = "move"
                # Reset gesture timer when no pinch is detected
                if self.prev_gesture == "left_click" or self.prev_gesture == "drag":
                    # We were dragging and now released
                    gesture = "release"
                self.gesture_start_time = None
                
        self.prev_gesture = gesture
        self.last_gesture_time = current_time
        return gesture
    
    def get_time(self):
        """Get current time in seconds"""
        import time
        return time.time()