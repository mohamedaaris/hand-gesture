import cv2
import mediapipe as mp
import numpy as np


class HandTracker:
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )
        self.mp_drawing = mp.solutions.drawing_utils
        self.mp_drawing_styles = mp.solutions.drawing_styles
        self.hand_landmarks = None
        
    def process_frame(self, image):
        """Process a frame to detect hand landmarks"""
        # Convert the BGR image to RGB
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        # Process the image and find hands
        results = self.hands.process(image_rgb)
        
        # Store landmarks if hand is detected
        if results.multi_hand_landmarks:
            self.hand_landmarks = results.multi_hand_landmarks[0]
        else:
            self.hand_landmarks = None
            
        return image
    
    def get_finger_positions(self):
        """Extract finger tip positions from hand landmarks"""
        if not self.hand_landmarks:
            return {}
            
        # Landmark indices for fingertips
        finger_tips = {
            'thumb': 4,
            'index': 8,
            'middle': 12,
            'ring': 16,
            'pinky': 20
        }
        
        # Get positions of all finger tips
        positions = {}
        for finger, landmark_idx in finger_tips.items():
            landmark = self.hand_landmarks.landmark[landmark_idx]
            positions[finger] = (landmark.x, landmark.y, landmark.z)
            
        return positions
    
    def draw_landmarks(self, image):
        """Draw hand landmarks on the image"""
        if self.hand_landmarks:
            self.mp_drawing.draw_landmarks(
                image,
                self.hand_landmarks,
                self.mp_hands.HAND_CONNECTIONS,
                self.mp_drawing_styles.get_default_hand_landmarks_style(),
                self.mp_drawing_styles.get_default_hand_connections_style()
            )