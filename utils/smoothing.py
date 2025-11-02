class ExponentialSmoother:
    def __init__(self, alpha=0.3):
        """
        Exponential smoothing for mouse movement
        alpha: smoothing factor (0 < alpha < 1)
               Higher values = less smoothing, lower values = more smoothing
        """
        self.alpha = alpha
        self.smoothed_x = None
        self.smoothed_y = None
        
    def smooth(self, x, y):
        """
        Apply exponential smoothing to coordinates
        """
        if self.smoothed_x is None or self.smoothed_y is None:
            # First sample, initialize
            self.smoothed_x = x
            self.smoothed_y = y
        else:
            # Apply exponential smoothing
            self.smoothed_x = self.alpha * x + (1 - self.alpha) * self.smoothed_x
            self.smoothed_y = self.alpha * y + (1 - self.alpha) * self.smoothed_y
            
        return self.smoothed_x, self.smoothed_y
    
    def reset(self):
        """Reset the smoother"""
        self.smoothed_x = None
        self.smoothed_y = None