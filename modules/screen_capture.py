"""
Screen Capture Module for Poker JARVIS

Provides fast, configurable screen capture using the mss library.
Supports continuous background capture for real-time poker table monitoring.

Sample regions configuration:
{
    'hole_card_1': {'x': 350, 'y': 600, 'width': 50, 'height': 70},
    'hole_card_2': {'x': 410, 'y': 600, 'width': 50, 'height': 70},
    'flop_1': {'x': 500, 'y': 300, 'width': 50, 'height': 70},
    'flop_2': {'x': 560, 'y': 300, 'width': 50, 'height': 70},
    'flop_3': {'x': 620, 'y': 300, 'width': 50, 'height': 70},
    'turn': {'x': 680, 'y': 300, 'width': 50, 'height': 70},
    'river': {'x': 740, 'y': 300, 'width': 50, 'height': 70},
    'pot': {'x': 600, 'y': 250, 'width': 150, 'height': 40},
    'current_bet': {'x': 600, 'y': 400, 'width': 150, 'height': 40}
}
"""

import time
import threading
from typing import Dict, Optional
import numpy as np
import mss


class ScreenCapture:
    """
    Fast screen capture system for poker table monitoring.
    Uses mss library for high-performance screenshot capture.
    """
    
    def __init__(self, regions: Dict[str, Dict[str, int]]):
        """
        Initialize screen capture with configurable regions.
        
        Args:
            regions: Dictionary mapping region names to coordinate dicts.
                    Each region dict must have: x, y, width, height
        """
        self.regions = regions
        self.sct = None  # Will be created per-thread
        self.latest_frame = {}
        self._capture_thread = None
        self._stop_capture = threading.Event()
        self._lock = threading.Lock()
        
        # Validate regions on initialization
        self._validate_regions()
    
    def _validate_regions(self):
        """Validate that all regions have required keys."""
        required_keys = {'x', 'y', 'width', 'height'}
        for region_name, region_data in self.regions.items():
            if not isinstance(region_data, dict):
                raise ValueError(f"Region '{region_name}' must be a dictionary")
            
            missing_keys = required_keys - set(region_data.keys())
            if missing_keys:
                raise ValueError(
                    f"Region '{region_name}' missing required keys: {missing_keys}"
                )
            
            # Validate values are positive integers
            for key in required_keys:
                if not isinstance(region_data[key], int) or region_data[key] < 0:
                    raise ValueError(
                        f"Region '{region_name}' key '{key}' must be a positive integer"
                    )
    
    def capture_region(self, region: Dict[str, int], sct_instance=None) -> Optional[np.ndarray]:
        """
        Capture a single screen region.
        
        Args:
            region: Dictionary with keys: x, y, width, height
            sct_instance: Optional mss instance (for thread safety)
        
        Returns:
            NumPy array in BGR format (OpenCV compatible), or None if capture fails
        """
        try:
            # Use provided instance or create/use main instance
            if sct_instance is None:
                if self.sct is None:
                    self.sct = mss.mss()
                sct_instance = self.sct
            
            # mss expects: left, top, width, height
            monitor = {
                "left": region['x'],
                "top": region['y'],
                "width": region['width'],
                "height": region['height']
            }
            
            # Capture screenshot
            screenshot = sct_instance.grab(monitor)
            
            # Convert to numpy array (BGRA format from mss)
            img = np.array(screenshot)
            
            # Convert BGRA to BGR (remove alpha channel for OpenCV compatibility)
            img_bgr = img[:, :, :3]
            
            return img_bgr
            
        except Exception as e:
            print(f"Error capturing region {region}: {e}")
            return None
    
    def capture_all_regions(self) -> Dict[str, Optional[np.ndarray]]:
        """
        Capture all configured regions.
        
        Returns:
            Dictionary mapping region names to captured images (NumPy arrays)
        """
        captured_frames = {}
        
        for region_name, region_data in self.regions.items():
            try:
                img = self.capture_region(region_data)
                captured_frames[region_name] = img
            except Exception as e:
                print(f"Error capturing region '{region_name}': {e}")
                captured_frames[region_name] = None
        
        return captured_frames
    
    def _continuous_capture_loop(self, interval: float):
        """
        Internal method for continuous capture thread.
        Creates its own mss instance for thread safety.
        
        Args:
            interval: Time in seconds between captures
        """
        print(f"Starting continuous capture (interval: {interval}s)")
        
        # Create thread-local mss instance
        thread_sct = mss.mss()
        
        try:
            while not self._stop_capture.is_set():
                try:
                    # Capture all regions using thread-local instance
                    captured_frames = {}
                    for region_name, region_data in self.regions.items():
                        try:
                            img = self.capture_region(region_data, sct_instance=thread_sct)
                            captured_frames[region_name] = img
                        except Exception as e:
                            print(f"Error capturing region '{region_name}': {e}")
                            captured_frames[region_name] = None
                    
                    # Update latest frame with thread safety
                    with self._lock:
                        self.latest_frame = captured_frames
                    
                    # Wait for next capture interval
                    self._stop_capture.wait(interval)
                    
                except Exception as e:
                    print(f"Error in continuous capture loop: {e}")
                    time.sleep(interval)
        finally:
            # Clean up thread-local mss instance
            thread_sct.close()
            print("Continuous capture stopped")
    
    def start_continuous_capture(self, interval: float = 2.0):
        """
        Start continuous background capture in a separate thread.
        
        Args:
            interval: Time in seconds between captures (default: 2.0)
        """
        if self._capture_thread is not None and self._capture_thread.is_alive():
            print("Continuous capture already running")
            return
        
        # Reset stop event
        self._stop_capture.clear()
        
        # Start capture thread
        self._capture_thread = threading.Thread(
            target=self._continuous_capture_loop,
            args=(interval,),
            daemon=True
        )
        self._capture_thread.start()
    
    def get_latest_frame(self) -> Dict[str, Optional[np.ndarray]]:
        """
        Get the most recently captured frame.
        
        Returns:
            Dictionary mapping region names to captured images
        """
        with self._lock:
            return self.latest_frame.copy()
    
    def stop(self):
        """Stop continuous capture thread."""
        if self._capture_thread is None or not self._capture_thread.is_alive():
            print("No continuous capture running")
            return
        
        print("Stopping continuous capture...")
        self._stop_capture.set()
        
        # Wait for thread to finish (with timeout)
        self._capture_thread.join(timeout=5.0)
        
        if self._capture_thread.is_alive():
            print("Warning: Capture thread did not stop cleanly")
        else:
            print("Continuous capture stopped successfully")
    
    def __del__(self):
        """Cleanup when object is destroyed."""
        try:
            self.stop()
            if hasattr(self, 'sct'):
                self.sct.close()
        except Exception:
            pass


# Example usage
if __name__ == "__main__":
    # Sample configuration for pokernow.club
    sample_regions = {
        'hole_card_1': {'x': 350, 'y': 600, 'width': 50, 'height': 70},
        'hole_card_2': {'x': 410, 'y': 600, 'width': 50, 'height': 70},
        'flop_1': {'x': 500, 'y': 300, 'width': 50, 'height': 70},
        'flop_2': {'x': 560, 'y': 300, 'width': 50, 'height': 70},
        'flop_3': {'x': 620, 'y': 300, 'width': 50, 'height': 70},
        'turn': {'x': 680, 'y': 300, 'width': 50, 'height': 70},
        'river': {'x': 740, 'y': 300, 'width': 50, 'height': 70},
        'pot': {'x': 600, 'y': 250, 'width': 150, 'height': 40},
        'current_bet': {'x': 600, 'y': 400, 'width': 150, 'height': 40}
    }
    
    # Initialize screen capture
    print("Initializing screen capture...")
    capture = ScreenCapture(sample_regions)
    
    # Test single region capture
    print("\nTesting single region capture...")
    hole_card_img = capture.capture_region(sample_regions['hole_card_1'])
    if hole_card_img is not None:
        print(f"✓ Captured hole_card_1: shape {hole_card_img.shape}")
    else:
        print("✗ Failed to capture hole_card_1")
    
    # Test all regions capture
    print("\nTesting all regions capture...")
    all_frames = capture.capture_all_regions()
    print(f"✓ Captured {len(all_frames)} regions")
    for region_name, img in all_frames.items():
        if img is not None:
            print(f"  {region_name}: {img.shape}")
        else:
            print(f"  {region_name}: Failed")
    
    # Test continuous capture
    print("\nTesting continuous capture (5 seconds)...")
    capture.start_continuous_capture(interval=1.0)
    
    time.sleep(5)
    
    latest = capture.get_latest_frame()
    print(f"✓ Latest frame has {len(latest)} regions")
    
    # Stop capture
    capture.stop()
    print("\n✓ Screen capture test complete")
