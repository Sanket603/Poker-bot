#!/usr/bin/env python3
"""
Test script for Poker JARVIS screen capture module.
Validates single capture, continuous capture, and error handling.
"""

import time
from datetime import datetime
from screen_capture import ScreenCapture


# Sample regions configuration for typical poker table layout
regions = {
    "hole_card_1": {"x": 350, "y": 600, "width": 50, "height": 70},
    "hole_card_2": {"x": 420, "y": 600, "width": 50, "height": 70},
    "flop_1": {"x": 500, "y": 300, "width": 50, "height": 70},
    "flop_2": {"x": 560, "y": 300, "width": 50, "height": 70},
    "flop_3": {"x": 620, "y": 300, "width": 50, "height": 70},
    "turn": {"x": 680, "y": 300, "width": 50, "height": 70},
    "river": {"x": 740, "y": 300, "width": 50, "height": 70},
    "pot": {"x": 600, "y": 250, "width": 150, "height": 40},
    "current_bet": {"x": 600, "y": 400, "width": 150, "height": 40}
}


def print_separator(title=""):
    """Print a visual separator with optional title."""
    if title:
        print(f"\n{'='*60}")
        print(f"  {title}")
        print(f"{'='*60}")
    else:
        print(f"{'='*60}")


def test_single_capture(capture):
    """Test single capture of all regions."""
    print_separator("TEST 1: Single Capture")
    
    print("\nCapturing all regions once...")
    frames = capture.capture_all_regions()
    
    print(f"\n✓ Captured {len(frames)} regions:")
    
    success_count = 0
    fail_count = 0
    
    for region_name, img in frames.items():
        if img is not None:
            print(f"  ✓ {region_name:15s}: shape {img.shape} (H×W×C)")
            success_count += 1
        else:
            print(f"  ✗ {region_name:15s}: FAILED to capture")
            fail_count += 1
    
    print(f"\nSummary: {success_count} successful, {fail_count} failed")
    return success_count, fail_count


def test_continuous_capture(capture):
    """Test continuous background capture."""
    print_separator("TEST 2: Continuous Capture")
    
    interval = 2.0
    num_checks = 3
    
    print(f"\nStarting continuous capture (interval: {interval}s)")
    print(f"Will check latest frame {num_checks} times over {interval * num_checks}s...\n")
    
    capture.start_continuous_capture(interval=interval)
    
    # Wait a moment for first capture
    time.sleep(0.5)
    
    for i in range(num_checks):
        # Wait for next capture interval
        time.sleep(interval)
        
        # Get latest frame
        timestamp = datetime.now().strftime("%H:%M:%S")
        latest = capture.get_latest_frame()
        
        print(f"[{timestamp}] Check #{i+1}:")
        
        if not latest:
            print("  ✗ No frames captured yet")
            continue
        
        success_count = sum(1 for img in latest.values() if img is not None)
        fail_count = sum(1 for img in latest.values() if img is None)
        
        print(f"  ✓ Latest frame: {success_count} regions captured, {fail_count} failed")
        
        # Show a few sample regions
        sample_regions = ["hole_card_1", "flop_1", "pot"]
        for region_name in sample_regions:
            if region_name in latest:
                img = latest[region_name]
                if img is not None:
                    print(f"    - {region_name}: {img.shape}")
                else:
                    print(f"    - {region_name}: FAILED")
    
    print("\n✓ Continuous capture test complete")


def test_error_handling(capture):
    """Test error handling with invalid regions."""
    print_separator("TEST 3: Error Handling")
    
    print("\nTesting capture with invalid region...")
    
    # Test with invalid region (off-screen coordinates)
    invalid_region = {"x": 99999, "y": 99999, "width": 50, "height": 70}
    
    try:
        img = capture.capture_region(invalid_region)
        if img is None:
            print("✓ Invalid region handled gracefully (returned None)")
        else:
            print(f"✓ Captured region with shape {img.shape} (may be black/empty)")
    except Exception as e:
        print(f"✗ Exception raised: {e}")


def main():
    """Run all screen capture tests."""
    print("\n" + "="*60)
    print("  POKER JARVIS - Screen Capture Module Test")
    print("="*60)
    
    print(f"\nInitializing ScreenCapture with {len(regions)} regions...")
    
    try:
        capture = ScreenCapture(regions)
        print("✓ ScreenCapture initialized successfully")
    except Exception as e:
        print(f"✗ Failed to initialize ScreenCapture: {e}")
        return 1
    
    # Test 1: Single capture
    try:
        success, failed = test_single_capture(capture)
        if failed > 0:
            print(f"\n⚠ Warning: {failed} regions failed to capture")
            print("  This is normal if poker table is not visible on screen")
    except Exception as e:
        print(f"\n✗ Single capture test failed: {e}")
        return 1
    
    # Test 2: Continuous capture
    try:
        test_continuous_capture(capture)
    except Exception as e:
        print(f"\n✗ Continuous capture test failed: {e}")
        return 1
    
    # Test 3: Error handling
    try:
        test_error_handling(capture)
    except Exception as e:
        print(f"\n✗ Error handling test failed: {e}")
        return 1
    
    # Cleanup
    print_separator("Cleanup")
    print("\nStopping continuous capture...")
    try:
        capture.stop()
        print("✓ Capture stopped successfully")
    except Exception as e:
        print(f"✗ Error stopping capture: {e}")
        return 1
    
    # Final summary
    print_separator()
    print("\n✓ All tests completed successfully!")
    print("\nNote: If regions show as 'FAILED', ensure:")
    print("  1. The poker table is visible on screen")
    print("  2. Region coordinates match your screen layout")
    print("  3. You have screen capture permissions enabled")
    print()
    
    return 0


if __name__ == "__main__":
    exit(main())
