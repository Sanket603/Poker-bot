#!/usr/bin/env python3
"""
Test script for Poker JARVIS card detection module.
Validates YOLOv8 card detection on sample images.

Where to get test images:
1. Download from Roboflow Universe:
   - Search "playing cards" dataset
   - Download sample images from the dataset
   
2. Take your own photos:
   - Use phone camera to photograph playing cards
   - Crop to individual cards or small groups
   - Save as .jpg or .png
   
3. Screenshot from poker games:
   - Take screenshot of pokernow.club
   - Crop to card regions
   - Save as test images

4. Use online card images:
   - Search "playing card png" on Google Images
   - Download individual card images
   - Ensure good quality and clear visibility
"""

import cv2
import numpy as np
from pathlib import Path
from card_detection import CardDetector


def print_separator(title=""):
    """Print a visual separator."""
    if title:
        print(f"\n{'='*60}")
        print(f"  {title}")
        print(f"{'='*60}")
    else:
        print(f"{'='*60}")


def print_expected_labels():
    """Print all expected card labels for YOLOv8 model."""
    print("\nExpected Card Labels (52 total):")
    print("-" * 60)
    
    suits = [('Hearts', 'H'), ('Diamonds', 'D'), ('Clubs', 'C'), ('Spades', 'S')]
    ranks = ['A', '2', '3', '4', '5', '6', '7', '8', '9', 'T', 'J', 'Q', 'K']
    
    for suit_name, suit_code in suits:
        labels = [f"{rank}{suit_code}" for rank in ranks]
        print(f"  {suit_name:10s}: {', '.join(labels)}")
    
    print("\nFormat: <Rank><Suit>")
    print("  Ranks: A, 2-9, T (Ten), J (Jack), Q (Queen), K (King)")
    print("  Suits: H (Hearts), D (Diamonds), C (Clubs), S (Spades)")


def load_test_image(image_path):
    """
    Load a test image from file.
    
    Args:
        image_path: Path to image file (.jpg, .png, etc.)
    
    Returns:
        Image as BGR NumPy array, or None if failed
    """
    try:
        image = cv2.imread(str(image_path))
        
        if image is None:
            print(f"✗ Failed to load image: {image_path}")
            print("  Ensure the file exists and is a valid image format")
            return None
        
        print(f"✓ Loaded image: {image_path}")
        print(f"  Shape: {image.shape} (H×W×C)")
        print(f"  Size: {image.shape[1]}×{image.shape[0]} pixels")
        
        return image
        
    except Exception as e:
        print(f"✗ Error loading image: {e}")
        return None


def test_single_detection(detector, image, conf_thresh=0.6):
    """Test detection on a single image."""
    print_separator("Test 1: Single Image Detection")
    
    print(f"\nRunning detection (confidence threshold: {conf_thresh})...")
    
    try:
        cards = detector.detect(image, conf_thresh=conf_thresh)
        
        print(f"\n✓ Detection complete!")
        print(f"✓ Found {len(cards)} card(s)")
        
        if len(cards) == 0:
            print("\n⚠ No cards detected. Try:")
            print("  1. Lowering confidence threshold (e.g., 0.4)")
            print("  2. Using a clearer image")
            print("  3. Ensuring the model is trained on similar cards")
            return
        
        print("\nDetected Cards:")
        print("-" * 60)
        
        for i, card in enumerate(cards, 1):
            label = card['label']
            confidence = card['confidence']
            bbox = card['bbox']
            
            # Get card info
            info = detector.get_card_info(label)
            
            print(f"\n{i}. {info['rank']} of {info['suit']} ({label})")
            print(f"   Confidence: {confidence:.2%}")
            print(f"   Bounding Box: [{bbox[0]:.1f}, {bbox[1]:.1f}, {bbox[2]:.1f}, {bbox[3]:.1f}]")
            print(f"   Position: ({(bbox[0]+bbox[2])/2:.0f}, {(bbox[1]+bbox[3])/2:.0f})")
        
        # Show formatted card list
        card_list = detector.format_card_list(cards)
        print(f"\nFormatted: {card_list}")
        
        # Show best detection
        best = detector.get_best_detection(cards)
        if best:
            info = detector.get_card_info(best['label'])
            print(f"Highest Confidence: {info['rank']} of {info['suit']} ({best['confidence']:.2%})")
        
    except Exception as e:
        print(f"\n✗ Detection failed: {e}")


def test_multiple_detections(detector, images_dict, conf_thresh=0.6):
    """Test detection on multiple images."""
    print_separator("Test 2: Multiple Image Detection")
    
    print(f"\nRunning detection on {len(images_dict)} images...")
    
    try:
        results = detector.detect_multiple(images_dict, conf_thresh=conf_thresh)
        
        print(f"\n✓ Detection complete!")
        
        total_cards = sum(len(cards) for cards in results.values())
        print(f"✓ Found {total_cards} total card(s) across all images")
        
        print("\nResults by Region:")
        print("-" * 60)
        
        for region_name, cards in results.items():
            card_str = detector.format_card_list(cards)
            print(f"  {region_name:15s}: {card_str}")
            
            if cards:
                for card in cards:
                    print(f"    └─ Confidence: {card['confidence']:.2%}")
        
    except Exception as e:
        print(f"\n✗ Multiple detection failed: {e}")


def test_with_different_thresholds(detector, image):
    """Test detection with different confidence thresholds."""
    print_separator("Test 3: Confidence Threshold Comparison")
    
    thresholds = [0.3, 0.5, 0.7, 0.9]
    
    print("\nTesting different confidence thresholds...")
    print("-" * 60)
    
    for thresh in thresholds:
        try:
            cards = detector.detect(image, conf_thresh=thresh)
            card_str = detector.format_card_list(cards)
            print(f"  Threshold {thresh:.1f}: {len(cards)} cards - {card_str}")
        except Exception as e:
            print(f"  Threshold {thresh:.1f}: Error - {e}")


def main():
    """Run all card detection tests."""
    
    print_separator("POKER JARVIS - Card Detection Test")
    
    # Print expected labels
    print_expected_labels()
    
    # Initialize detector
    print_separator("Initialization")
    
    weights_path = 'models/cards_yolov8.pt'
    print(f"\nLoading YOLOv8 model from: {weights_path}")
    
    try:
        detector = CardDetector(weights_path)
        print("✓ CardDetector initialized successfully")
    except FileNotFoundError:
        print(f"\n✗ Model weights not found: {weights_path}")
        print("\nTo get a trained model:")
        print("1. Download from Roboflow Universe (search 'playing cards yolov8')")
        print("2. Train your own using: .\\run.ps1 scripts/train_card_detector.py")
        print("3. See docs/YOLOV8_SETUP.md for detailed instructions")
        return 1
    except Exception as e:
        print(f"\n✗ Failed to initialize detector: {e}")
        return 1
    
    # Load test image
    print_separator("Loading Test Image")
    
    # User should replace this with their actual test image path
    test_image_path = 'test_images/sample_card.jpg'
    
    print(f"\nAttempting to load: {test_image_path}")
    print("(Replace this path with your actual test image)")
    
    image = load_test_image(test_image_path)
    
    if image is None:
        print("\n⚠ No test image available")
        print("\nTo test card detection:")
        print("1. Create a 'test_images' folder")
        print("2. Add card images (.jpg or .png)")
        print("3. Update test_image_path in this script")
        print("\nAlternatively, create a test image programmatically:")
        
        # Create a dummy test image
        print("\nCreating dummy test image for demonstration...")
        image = np.zeros((480, 640, 3), dtype=np.uint8)
        # Add some color to make it visible
        image[:] = (50, 50, 50)
        print("✓ Created dummy image (will likely detect nothing)")
    
    # Test 1: Single detection
    test_single_detection(detector, image, conf_thresh=0.6)
    
    # Test 2: Multiple detections
    print("\n")
    images_dict = {
        'test_image_1': image,
        'test_image_2': image,
    }
    test_multiple_detections(detector, images_dict, conf_thresh=0.6)
    
    # Test 3: Different thresholds
    print("\n")
    test_with_different_thresholds(detector, image)
    
    # Final summary
    print_separator()
    print("\n✓ Test complete")
    print("\nNext steps:")
    print("1. Add real card images to test_images/ folder")
    print("2. Update test_image_path in this script")
    print("3. Run again to see actual card detection results")
    print("4. Integrate with screen_capture module for live detection")
    print()
    
    return 0


if __name__ == "__main__":
    exit(main())
