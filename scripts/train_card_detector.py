#!/usr/bin/env python3
"""
YOLOv8 Card Detector Training Script for Poker JARVIS

This script trains a YOLOv8 model to detect playing cards.
Requires a labeled dataset in YOLOv8 format.

Usage:
    .\run.ps1 scripts/train_card_detector.py
"""

try:
    from ultralytics import YOLO
except ImportError:
    print("Error: ultralytics not installed")
    print("Install with: .\run.ps1 -m pip install ultralytics torch torchvision")
    exit(1)

import os
from pathlib import Path


def train_card_detector(
    data_yaml='datasets/playing_cards/data.yaml',
    model_size='n',  # n=nano, s=small, m=medium, l=large, x=xlarge
    epochs=100,
    imgsz=640,
    batch=16,
    device='0',  # '0' for GPU, 'cpu' for CPU
    name='cards_yolov8'
):
    """
    Train YOLOv8 model for playing card detection.
    
    Args:
        data_yaml: Path to dataset configuration file
        model_size: Model size (n, s, m, l, x)
        epochs: Number of training epochs
        imgsz: Input image size
        batch: Batch size
        device: Device to train on ('0' for GPU, 'cpu' for CPU)
        name: Experiment name
    """
    
    # Check if dataset exists
    if not os.path.exists(data_yaml):
        print(f"Error: Dataset configuration not found: {data_yaml}")
        print("\nPlease:")
        print("1. Download a playing cards dataset from Roboflow Universe")
        print("2. Extract to datasets/playing_cards/")
        print("3. Ensure data.yaml exists with correct paths")
        print("\nSee docs/YOLOV8_SETUP.md for detailed instructions")
        return
    
    print("="*60)
    print("  YOLOv8 Card Detector Training")
    print("="*60)
    print(f"\nConfiguration:")
    print(f"  Dataset: {data_yaml}")
    print(f"  Model: YOLOv8{model_size}")
    print(f"  Epochs: {epochs}")
    print(f"  Image size: {imgsz}")
    print(f"  Batch size: {batch}")
    print(f"  Device: {device}")
    print(f"  Experiment: {name}")
    print()
    
    # Load pretrained YOLOv8 model
    model_name = f'yolov8{model_size}.pt'
    print(f"Loading pretrained model: {model_name}...")
    model = YOLO(model_name)
    
    # Train the model
    print("\nStarting training...")
    print("This may take several hours depending on dataset size and hardware")
    print("-"*60)
    
    results = model.train(
        data=data_yaml,
        epochs=epochs,
        imgsz=imgsz,
        batch=batch,
        name=name,
        patience=20,        # Early stopping patience
        save=True,          # Save checkpoints
        device=device,
        workers=8,          # Number of dataloader workers
        project='runs/detect',
        
        # Augmentation settings
        hsv_h=0.015,        # HSV-Hue augmentation
        hsv_s=0.7,          # HSV-Saturation augmentation
        hsv_v=0.4,          # HSV-Value augmentation
        degrees=10.0,       # Rotation augmentation
        translate=0.1,      # Translation augmentation
        scale=0.5,          # Scale augmentation
        flipud=0.0,         # Vertical flip (cards don't flip vertically)
        fliplr=0.5,         # Horizontal flip
        mosaic=1.0,         # Mosaic augmentation
    )
    
    print("\n" + "="*60)
    print("  Training Complete!")
    print("="*60)
    
    # Evaluate the model
    print("\nEvaluating model on validation set...")
    metrics = model.val()
    
    print(f"\nPerformance Metrics:")
    print(f"  mAP50: {metrics.box.map50:.3f}")
    print(f"  mAP50-95: {metrics.box.map:.3f}")
    print(f"  Precision: {metrics.box.mp:.3f}")
    print(f"  Recall: {metrics.box.mr:.3f}")
    
    # Show where weights are saved
    weights_path = Path('runs/detect') / name / 'weights' / 'best.pt'
    print(f"\nBest weights saved to: {weights_path}")
    
    # Instructions for next steps
    print("\n" + "="*60)
    print("  Next Steps")
    print("="*60)
    print("\n1. Copy trained weights to models directory:")
    print(f"   mkdir models")
    print(f"   copy {weights_path} models\\cards_yolov8.pt")
    print("\n2. Test the model:")
    print("   .\run.ps1 scripts/test_card_detector.py")
    print("\n3. Use in Poker JARVIS:")
    print("   from modules.card_detection import CardDetector")
    print("   detector = CardDetector('models/cards_yolov8.pt')")
    print()


def main():
    """Main training function."""
    
    # Training configuration
    config = {
        'data_yaml': 'datasets/playing_cards/data.yaml',
        'model_size': 's',      # 's' = small (good balance of speed/accuracy)
        'epochs': 100,
        'imgsz': 640,
        'batch': 16,            # Reduce to 8 or 4 if out of memory
        'device': '0',          # Use '0' for GPU, 'cpu' for CPU
        'name': 'cards_yolov8'
    }
    
    # Check for GPU
    try:
        import torch
        if torch.cuda.is_available():
            print(f"✓ GPU detected: {torch.cuda.get_device_name(0)}")
            print(f"✓ CUDA version: {torch.version.cuda}")
        else:
            print("⚠ No GPU detected, training will use CPU (much slower)")
            print("  Consider using Google Colab for free GPU access")
            config['device'] = 'cpu'
            config['batch'] = 8  # Reduce batch size for CPU
    except ImportError:
        print("⚠ PyTorch not found, cannot check for GPU")
    
    print()
    
    # Start training
    train_card_detector(**config)


if __name__ == "__main__":
    main()
