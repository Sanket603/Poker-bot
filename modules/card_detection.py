"""
Card Detection Module for Poker JARVIS

Uses YOLOv8 for real-time playing card detection in poker table screenshots.
Detects and classifies all 52 playing cards with high accuracy.

Sample Usage:
    from card_detection import CardDetector
    import cv2
    
    # Load the trained model
    detector = CardDetector('models/cards_yolov8.pt')
    
    # Detect cards in an image
    image = cv2.imread('poker_table.png')
    cards = detector.detect(image, conf_thresh=0.6)
    
    # Print detected cards
    for card in cards:
        print(f"Card: {card['label']}, Confidence: {card['confidence']:.2f}")

Card Label Format:
    - Ranks: A, 2, 3, 4, 5, 6, 7, 8, 9, T (10), J, Q, K
    - Suits: H (Hearts), D (Diamonds), C (Clubs), S (Spades)
    - Examples: 'AH' (Ace of Hearts), 'KS' (King of Spades), 'TC' (Ten of Clubs)

Training Your Own Model:
    1. Get a playing cards dataset from Roboflow:
       - Visit: https://universe.roboflow.com/
       - Search for "playing cards" or "poker cards"
       - Popular dataset: "Playing Cards" by Roboflow (52 classes)
       - Download in YOLOv8 format
    
    2. Train YOLOv8 model:
       ```python
       from ultralytics import YOLO
       
       # Load pretrained YOLOv8 model
       model = YOLO('yolov8n.pt')  # nano model for speed
       
       # Train on your dataset
       results = model.train(
           data='path/to/data.yaml',
           epochs=100,
           imgsz=640,
           batch=16,
           name='cards_yolov8'
       )
       
       # Export trained weights
       # Weights saved to: runs/detect/cards_yolov8/weights/best.pt
       ```
    
    3. Use trained model:
       - Copy best.pt to models/cards_yolov8.pt
       - Use with CardDetector class

Pre-trained Weights:
    - You can find pre-trained playing card models on:
      * Roboflow Universe (search "playing cards yolov8")
      * GitHub repositories with poker/card detection projects
      * Train your own using the steps above
    
    - For best results with pokernow.club:
      * Collect screenshots from actual poker games
      * Annotate cards in various lighting conditions
      * Train on your specific card design/style
"""

from typing import List, Dict, Optional, Tuple
import numpy as np

try:
    from ultralytics import YOLO
except ImportError:
    raise ImportError(
        "YOLOv8 (ultralytics) is not installed.\n"
        "Install with: pip install ultralytics\n"
        "Also ensure you have PyTorch installed:\n"
        "  pip install torch torchvision\n"
        "For GPU support, visit: https://pytorch.org/get-started/locally/"
    )


class CardDetector:
    """
    YOLOv8-based playing card detector for poker table analysis.
    Detects and classifies all 52 playing cards in real-time.
    """
    
    def __init__(self, weights_path: str, device: str = 'auto'):
        """
        Initialize card detector with YOLOv8 model.
        
        Args:
            weights_path: Path to YOLOv8 weights file (.pt)
            device: Device to run inference on ('cpu', 'cuda', or 'auto')
                   'auto' will use GPU if available, otherwise CPU
        
        Raises:
            FileNotFoundError: If weights file doesn't exist
            RuntimeError: If model fails to load
        """
        self.weights_path = weights_path
        
        try:
            # Load YOLOv8 model
            self.model = YOLO(weights_path)
            
            # Set device
            if device == 'auto':
                # YOLOv8 automatically uses GPU if available
                pass
            else:
                self.model.to(device)
            
            # Get class names from model
            self.class_names = self.model.names
            
            print(f"✓ CardDetector initialized with {len(self.class_names)} card classes")
            print(f"✓ Model: {weights_path}")
            print(f"✓ Device: {self.model.device}")
            
        except FileNotFoundError:
            raise FileNotFoundError(
                f"Model weights not found: {weights_path}\n"
                f"Please ensure the .pt file exists or train a new model.\n"
                f"See module docstring for training instructions."
            )
        except Exception as e:
            raise RuntimeError(f"Failed to load YOLOv8 model: {e}")
    
    def detect(
        self, 
        image: np.ndarray, 
        conf_thresh: float = 0.6,
        iou_thresh: float = 0.45
    ) -> List[Dict]:
        """
        Detect playing cards in a single image.
        
        Args:
            image: Input image as BGR NumPy array (OpenCV format)
            conf_thresh: Confidence threshold (0.0-1.0), default 0.6
            iou_thresh: IoU threshold for NMS, default 0.45
        
        Returns:
            List of detected cards, each as a dict with:
                - label: Card label (e.g., 'AH', 'KS', '7D')
                - confidence: Detection confidence (0.0-1.0)
                - bbox: Bounding box as [x1, y1, x2, y2]
        """
        if image is None or image.size == 0:
            print("Warning: Empty image provided to detect()")
            return []
        
        try:
            # Run YOLOv8 inference
            results = self.model.predict(
                image,
                conf=conf_thresh,
                iou=iou_thresh,
                verbose=False  # Suppress output
            )
            
            # Parse results
            detected_cards = []
            
            for result in results:
                boxes = result.boxes
                
                for box in boxes:
                    # Get box coordinates
                    x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                    
                    # Get confidence and class
                    confidence = float(box.conf[0].cpu().numpy())
                    class_id = int(box.cls[0].cpu().numpy())
                    
                    # Get class name (card label)
                    label = self.class_names[class_id]
                    
                    detected_cards.append({
                        'label': label,
                        'confidence': confidence,
                        'bbox': [float(x1), float(y1), float(x2), float(y2)]
                    })
            
            return detected_cards
            
        except Exception as e:
            print(f"Error during card detection: {e}")
            return []
    
    def detect_multiple(
        self,
        images: Dict[str, np.ndarray],
        conf_thresh: float = 0.6,
        iou_thresh: float = 0.45
    ) -> Dict[str, List[Dict]]:
        """
        Detect cards in multiple image regions.
        
        Args:
            images: Dictionary mapping region names to images
            conf_thresh: Confidence threshold (0.0-1.0)
            iou_thresh: IoU threshold for NMS
        
        Returns:
            Dictionary mapping region names to lists of detected cards
        """
        results = {}
        
        for region_name, image in images.items():
            if image is None:
                results[region_name] = []
                continue
            
            cards = self.detect(image, conf_thresh, iou_thresh)
            results[region_name] = cards
        
        return results
    
    def get_card_info(self, label: str) -> Dict[str, str]:
        """
        Parse card label into rank and suit.
        
        Args:
            label: Card label (e.g., 'AH', 'KS', '7D')
        
        Returns:
            Dictionary with 'rank' and 'suit' keys
        """
        if len(label) < 2:
            return {'rank': 'unknown', 'suit': 'unknown'}
        
        rank = label[0]
        suit = label[1]
        
        # Map to full names
        rank_names = {
            'A': 'Ace', '2': 'Two', '3': 'Three', '4': 'Four',
            '5': 'Five', '6': 'Six', '7': 'Seven', '8': 'Eight',
            '9': 'Nine', 'T': 'Ten', 'J': 'Jack', 'Q': 'Queen', 'K': 'King'
        }
        
        suit_names = {
            'H': 'Hearts', 'D': 'Diamonds', 'C': 'Clubs', 'S': 'Spades'
        }
        
        return {
            'rank': rank_names.get(rank, rank),
            'suit': suit_names.get(suit, suit),
            'rank_short': rank,
            'suit_short': suit
        }
    
    def format_card_list(self, cards: List[Dict]) -> str:
        """
        Format detected cards as a readable string.
        
        Args:
            cards: List of detected card dicts
        
        Returns:
            Formatted string (e.g., "AH, KS, 7D")
        """
        if not cards:
            return "No cards detected"
        
        labels = [card['label'] for card in cards]
        return ", ".join(labels)
    
    def get_best_detection(self, cards: List[Dict]) -> Optional[Dict]:
        """
        Get the card with highest confidence from a list.
        
        Args:
            cards: List of detected card dicts
        
        Returns:
            Card dict with highest confidence, or None if list is empty
        """
        if not cards:
            return None
        
        return max(cards, key=lambda x: x['confidence'])


# Example usage and testing
if __name__ == "__main__":
    import cv2
    
    print("Card Detection Module - Example Usage\n")
    
    # Example 1: Initialize detector
    print("Example 1: Initialize CardDetector")
    print("-" * 50)
    try:
        detector = CardDetector('models/cards_yolov8.pt')
        print("✓ Detector initialized successfully\n")
    except FileNotFoundError:
        print("✗ Model weights not found at 'models/cards_yolov8.pt'")
        print("  Please train a model or download pre-trained weights")
        print("  See module docstring for instructions\n")
        exit(1)
    except Exception as e:
        print(f"✗ Error initializing detector: {e}\n")
        exit(1)
    
    # Example 2: Detect cards in a single image
    print("Example 2: Detect cards in an image")
    print("-" * 50)
    
    # Create a dummy image (in real use, load from screen capture)
    dummy_image = np.zeros((480, 640, 3), dtype=np.uint8)
    
    cards = detector.detect(dummy_image, conf_thresh=0.6)
    print(f"Detected {len(cards)} cards")
    
    for i, card in enumerate(cards, 1):
        info = detector.get_card_info(card['label'])
        print(f"  {i}. {info['rank']} of {info['suit']} "
              f"(confidence: {card['confidence']:.2f})")
    
    print()
    
    # Example 3: Detect cards in multiple regions
    print("Example 3: Detect cards in multiple regions")
    print("-" * 50)
    
    regions = {
        'hole_card_1': dummy_image,
        'hole_card_2': dummy_image,
        'flop_1': dummy_image
    }
    
    results = detector.detect_multiple(regions, conf_thresh=0.6)
    
    for region_name, cards in results.items():
        card_str = detector.format_card_list(cards)
        print(f"  {region_name}: {card_str}")
    
    print("\n✓ Card detection examples complete")
