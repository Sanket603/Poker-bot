# YOLOv8 Card Detection Setup Guide

This guide explains how to get or train a YOLOv8 model for playing card detection in Poker JARVIS.

## Quick Start: Use Pre-trained Model

### Option 1: Download from Roboflow Universe

1. Visit [Roboflow Universe](https://universe.roboflow.com/)
2. Search for "playing cards" or "poker cards"
3. Popular datasets:
   - "Playing Cards" by Roboflow (52 classes)
   - "Playing Cards Object Detection" 
   - "Poker Cards Detection"
4. Download the dataset in **YOLOv8 format**
5. Look for pre-trained weights (`.pt` files) in the dataset

### Option 2: Use Community Models

Check these sources for pre-trained models:
- GitHub: Search "yolov8 playing cards"
- Hugging Face: Search "playing cards detection"
- Roboflow: Many datasets include pre-trained weights

## Training Your Own Model

### Why Train Your Own?

- Better accuracy for your specific poker site (pokernow.club)
- Handles different card designs and lighting
- Optimized for your screen resolution and capture settings

### Step 1: Install Dependencies

```bash
.\run.ps1 -m pip install ultralytics torch torchvision
```

For GPU support (highly recommended):
- Visit https://pytorch.org/get-started/locally/
- Install CUDA-enabled PyTorch for your system

### Step 2: Collect Training Data

**Option A: Use Existing Dataset**

1. Download from Roboflow Universe
2. Choose "YOLOv8" format
3. Extract to `datasets/playing_cards/`

**Option B: Create Custom Dataset**

1. Take 100-200 screenshots of pokernow.club games
2. Use [Roboflow](https://roboflow.com/) or [LabelImg](https://github.com/heartexlabs/labelImg) to annotate
3. Label all 52 card classes: AH, 2H, 3H, ..., KS
4. Export in YOLOv8 format

### Step 3: Prepare Dataset Structure

```
datasets/playing_cards/
├── data.yaml          # Dataset configuration
├── train/
│   ├── images/
│   └── labels/
├── valid/
│   ├── images/
│   └── labels/
└── test/
    ├── images/
    └── labels/
```

**data.yaml example:**
```yaml
path: datasets/playing_cards
train: train/images
val: valid/images
test: test/images

nc: 52  # number of classes
names: ['AH', '2H', '3H', '4H', '5H', '6H', '7H', '8H', '9H', 'TH', 'JH', 'QH', 'KH',
        'AD', '2D', '3D', '4D', '5D', '6D', '7D', '8D', '9D', 'TD', 'JD', 'QD', 'KD',
        'AC', '2C', '3C', '4C', '5C', '6C', '7C', '8C', '9C', 'TC', 'JC', 'QC', 'KC',
        'AS', '2S', '3S', '4S', '5S', '6S', '7S', '8S', '9S', 'TS', 'JS', 'QS', 'KS']
```

### Step 4: Train the Model

Create `scripts/train_card_detector.py`:

```python
from ultralytics import YOLO

# Load a pretrained YOLOv8 model
# Options: yolov8n.pt (nano), yolov8s.pt (small), yolov8m.pt (medium)
# Nano is fastest, medium is most accurate
model = YOLO('yolov8n.pt')

# Train the model
results = model.train(
    data='datasets/playing_cards/data.yaml',
    epochs=100,              # Number of training epochs
    imgsz=640,              # Image size
    batch=16,               # Batch size (reduce if out of memory)
    name='cards_yolov8',    # Experiment name
    patience=20,            # Early stopping patience
    save=True,              # Save checkpoints
    device=0,               # GPU device (0 for first GPU, 'cpu' for CPU)
    workers=8,              # Number of worker threads
    project='runs/detect',  # Project directory
)

# Evaluate the model
metrics = model.val()

print(f"\nTraining complete!")
print(f"Best weights saved to: runs/detect/cards_yolov8/weights/best.pt")
print(f"mAP50: {metrics.box.map50:.3f}")
print(f"mAP50-95: {metrics.box.map:.3f}")
```

Run training:
```bash
.\run.ps1 scripts/train_card_detector.py
```

### Step 5: Use Trained Model

After training completes:

1. Copy the best weights:
   ```bash
   mkdir models
   copy runs\detect\cards_yolov8\weights\best.pt models\cards_yolov8.pt
   ```

2. Test the model:
   ```python
   from modules.card_detection import CardDetector
   
   detector = CardDetector('models/cards_yolov8.pt')
   ```

## Model Performance Tips

### For Speed (Real-time Detection)
- Use YOLOv8n (nano) model
- Reduce image size: `imgsz=416` or `imgsz=320`
- Use GPU if available
- Target: <100ms per frame

### For Accuracy
- Use YOLOv8m (medium) or YOLOv8l (large)
- Larger image size: `imgsz=640` or `imgsz=800`
- More training epochs: 150-200
- Data augmentation in training

### For Poker JARVIS
- **Recommended**: YOLOv8s (small) - good balance
- Image size: 640x640
- Target: <200ms per frame
- Confidence threshold: 0.6-0.7

## Testing Your Model

Create `scripts/test_card_detector.py`:

```python
from modules.card_detection import CardDetector
from modules.screen_capture import ScreenCapture
import cv2

# Initialize detector
detector = CardDetector('models/cards_yolov8.pt')

# Initialize screen capture
regions = {
    'hole_card_1': {'x': 350, 'y': 600, 'width': 50, 'height': 70},
    'hole_card_2': {'x': 420, 'y': 600, 'width': 50, 'height': 70},
}
capture = ScreenCapture(regions)

# Capture and detect
frames = capture.capture_all_regions()
results = detector.detect_multiple(frames, conf_thresh=0.6)

# Print results
for region, cards in results.items():
    print(f"{region}: {detector.format_card_list(cards)}")
```

## Troubleshooting

### "No module named 'ultralytics'"
```bash
.\run.ps1 -m pip install ultralytics
```

### "CUDA out of memory"
- Reduce batch size: `batch=8` or `batch=4`
- Use smaller model: `yolov8n.pt` instead of `yolov8m.pt`
- Reduce image size: `imgsz=416`

### Low Detection Accuracy
- Collect more training data (aim for 500+ images)
- Ensure good variety in lighting, angles, card positions
- Train for more epochs (150-200)
- Use data augmentation
- Try a larger model (yolov8m or yolov8l)

### Slow Inference
- Use GPU instead of CPU
- Use smaller model (yolov8n)
- Reduce image size
- Lower confidence threshold slightly

## Resources

- [Ultralytics YOLOv8 Docs](https://docs.ultralytics.com/)
- [Roboflow Universe](https://universe.roboflow.com/)
- [YOLOv8 Training Tutorial](https://docs.ultralytics.com/modes/train/)
- [Playing Cards Dataset](https://universe.roboflow.com/augmented-startups/playing-cards-ow27d)

## Next Steps

After setting up card detection:
1. Integrate with screen capture module
2. Add OCR for pot/bet amounts
3. Build game state manager
4. Implement opponent profiling
