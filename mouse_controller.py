import pyautogui
import numpy as np
from utils.smoothing import ExponentialSmoother
import platform
import os


class MouseController:
    def __init__(self):
        # Get screen size
        self.screen_width, self.screen_height = pyautogui.size()
        
        # Initialize smoother for mouse movement
        self.smoother = ExponentialSmoother(alpha=0.4)  # Increased smoothing
        
        # Store previous positions for drag operation
        self.prev_x, self.prev_y = None, None
        self.is_dragging = False
        
        # Camera frame dimensions (will be updated dynamically)
        self.frame_width = 640
        self.frame_height = 480
        
        # Sensitivity adjustment
        self.sensitivity = 1.5
        
        # Track if show desktop has been triggered to prevent repeated actions
        self.show_desktop_triggered = False
        
    def map_to_screen_coordinates(self, x, y):
        """Map camera coordinates to screen coordinates"""
        # Invert Y axis because camera Y increases downward but screen Y increases upward
        # Apply sensitivity adjustment
        adjusted_x = x * self.sensitivity
        adjusted_y = y * self.sensitivity
        
        screen_x = np.interp(adjusted_x, (0, 1), (0, self.screen_width))
        screen_y = np.interp(adjusted_y, (0, 1), (self.screen_height, 0))
        return screen_x, screen_y
    
    def show_desktop(self):
        """Show desktop using OS-specific shortcuts"""
        system = platform.system()
        if system == "Windows":
            # Windows: Win + D
            pyautogui.hotkey('win', 'd')
        elif system == "Darwin":  # macOS
            # macOS: F11 or Cmd + F3 (depends on settings)
            pyautogui.press('f11')
        else:  # Linux and others
            # Try common Linux shortcuts
            try:
                pyautogui.hotkey('ctrl', 'alt', 'd')
            except:
                pyautogui.hotkey('win', 'd')
    
    def perform_action(self, gesture, finger_positions):
        """Perform mouse action based on detected gesture"""
        if not finger_positions or 'index' not in finger_positions:
            return
            
        # Get index finger position (used for cursor movement)
        index_x, index_y, _ = finger_positions['index']
        
        # Map to screen coordinates
        screen_x, screen_y = self.map_to_screen_coordinates(index_x, index_y)
        
        # Apply smoothing
        smooth_x, smooth_y = self.smoother.smooth(screen_x, screen_y)
        
        if gesture == "move":
            # Move mouse cursor
            pyautogui.moveTo(smooth_x, smooth_y)
            self.prev_x, self.prev_y = smooth_x, smooth_y
            self.is_dragging = False
            # Reset show desktop trigger when moving
            self.show_desktop_triggered = False
            
        elif gesture == "fist_detecting":
            # Fist is being detected but not yet triggered
            pass
            
        elif gesture == "show_desktop":
            # Show desktop action
            if not self.show_desktop_triggered:
                self.show_desktop()
                self.show_desktop_triggered = True
                # Reset dragging state when showing desktop
                if self.is_dragging:
                    pyautogui.mouseUp(button='left')
                    self.is_dragging = False
                
        elif gesture == "left_click":
            # Left click - only click once when gesture is first detected
            if not self.is_dragging:
                pyautogui.click(button='left')
                # Reset show desktop trigger after clicking
                self.show_desktop_triggered = False
                
        elif gesture == "drag":
            # Start or continue drag operation
            if not self.is_dragging:
                # Start dragging
                pyautogui.mouseDown(button='left')
                self.is_dragging = True
            else:
                # Continue dragging
                pyautogui.moveTo(smooth_x, smooth_y)
            self.prev_x, self.prev_y = smooth_x, smooth_y
            # Reset show desktop trigger when dragging
            self.show_desktop_triggered = False
                
        elif gesture == "release":
            # Release drag operation
            if self.is_dragging:
                pyautogui.mouseUp(button='left')
                self.is_dragging = False
                # Reset show desktop trigger after releasing
                self.show_desktop_triggered = False
                
        elif gesture == "right_click":
            # Right click
            pyautogui.click(button='right')
            # Reset show desktop trigger after right clicking
            self.show_desktop_triggered = False