"""
Model training script for signature verification
"""

import numpy as np
import cv2
import os
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from signature_model import SignatureModel
from image_processor import ImageProcessor

def create_dummy_training_data(num_samples=100):
    """
    Create dummy training data for demonstration
    In production, use real signature images
    """
    print(f"Creating dummy training data ({num_samples} samples)...")
    
    X_train = []
    y_train = []
    X_val = []
    y_val = []
    
    image_processor = ImageProcessor()
    target_size = (256, 128)
    
    # Create dummy images (genuine and forged signatures)
    for i in range(num_samples):
        # Genuine signature
        img = np.ones((128, 256), dtype=np.uint8) * 255
        # Draw random lines (simulating signature)
        for _ in range(5):
            pt1 = (np.random.randint(0, 256), np.random.randint(0, 128))
            pt2 = (np.random.randint(0, 256), np.random.randint(0, 128))
            cv2.line(img, pt1, pt2, 0, 2)
        
        # Normalize
        img = image_processor.normalize_image(img)
        if len(img.shape) == 2:
            img = np.expand_dims(img, axis=-1)
        
        # Split into train/val
        if i % 5 == 0:  # 20% validation
            X_val.append(img)
            y_val.append(1)  # Genuine
        else:
            X_train.append(img)
            y_train.append(1)  # Genuine
    
    # Add forged signatures (variations)
    for i in range(num_samples // 2):
        img = np.ones((128, 256), dtype=np.uint8) * 255
        # Draw different patterns (simulating forged signature)
        for _ in range(3):
            pt1 = (np.random.randint(0, 256), np.random.randint(0, 128))
            pt2 = (np.random.randint(0, 256), np.random.randint(0, 128))
            cv2.line(img, pt1, pt2, 50, 1)  # Different style
        
        img = image_processor.normalize_image(img)
        if len(img.shape) == 2:
            img = np.expand_dims(img, axis=-1)
        
        if i % 5 == 0:
            X_val.append(img)
            y_val.append(0)  # Forged
        else:
            X_train.append(img)
            y_train.append(0)  # Forged
    
    X_train = np.array(X_train)
    y_train = np.array(y_train)
    X_val = np.array(X_val)
    y_val = np.array(y_val)
    
    print(f"Training data shape: {X_train.shape}")
    print(f"Validation data shape: {X_val.shape}")
    
    return (X_train, y_train), (X_val, y_val)

def load_custom_training_data(data_dir):
    """
    Load custom training data from directory
    Expected structure:
    data/
    ├── genuine/
    │   └── *.png
    └── forged/
        └── *.png
    """
    print(f"Loading custom training data from {data_dir}...")
    
    X_train = []
    y_train = []
    X_val = []
    y_val = []
    
    image_processor = ImageProcessor()
    
    # Load genuine signatures
    genuine_dir = os.path.join(data_dir, 'genuine')
    if os.path.exists(genuine_dir):
        genuine_files = list(Path(genuine_dir).glob('*.png'))
        for idx, img_path in enumerate(genuine_files):
            img = cv2.imread(str(img_path), cv2.IMREAD_GRAYSCALE)
            img = image_processor.resize_image(img)
            img = image_processor.normalize_image(img)
            if len(img.shape) == 2:
                img = np.expand_dims(img, axis=-1)
            
            if idx % 5 == 0:
                X_val.append(img)
                y_val.append(1)
            else:
                X_train.append(img)
                y_train.append(1)
    
    # Load forged signatures
    forged_dir = os.path.join(data_dir, 'forged')
    if os.path.exists(forged_dir):
        forged_files = list(Path(forged_dir).glob('*.png'))
        for idx, img_path in enumerate(forged_files):
            img = cv2.imread(str(img_path), cv2.IMREAD_GRAYSCALE)
            img = image_processor.resize_image(img)
            img = image_processor.normalize_image(img)
            if len(img.shape) == 2:
                img = np.expand_dims(img, axis=-1)
            
            if idx % 5 == 0:
                X_val.append(img)
                y_val.append(0)
            else:
                X_train.append(img)
                y_train.append(0)
    
    X_train = np.array(X_train)
    y_train = np.array(y_train)
    X_val = np.array(X_val)
    y_val = np.array(y_val)
    
    return (X_train, y_train), (X_val, y_val)

def train_model(use_custom_data=False, data_dir='../data', epochs=50):
    """
    Train the signature verification model
    """
    print("=" * 60)
    print("Signature Model Training")
    print("=" * 60)
    print()
    
    # Initialize model
    signature_model = SignatureModel()
    
    # Load training data
    if use_custom_data and os.path.exists(data_dir):
        training_data, validation_data = load_custom_training_data(data_dir)
    else:
        training_data, validation_data = create_dummy_training_data(num_samples=100)
    
    print(f"\nTraining with {len(training_data[0])} samples")
    print(f"Validating with {len(validation_data[0])} samples")
    print()
    
    # Train model
    print("Training model...")
    history = signature_model.train(training_data, validation_data, epochs=epochs)
    
    if history:
        print("\n✓ Model training completed!")
        print(f"  Model saved to: {signature_model.model_path}")
        print(f"  Total parameters: {signature_model.model.count_params():,}")
    else:
        print("\n✗ Model training failed!")
        return False
    
    return True

def evaluate_model():
    """
    Evaluate model performance
    """
    print("Evaluating model...")
    
    signature_model = SignatureModel()
    
    # Create test data
    training_data, validation_data = create_dummy_training_data(num_samples=50)
    X_val, y_val = validation_data
    
    # Evaluate
    loss, accuracy = signature_model.model.evaluate(X_val, y_val)
    
    print(f"Validation Loss: {loss:.4f}")
    print(f"Validation Accuracy: {accuracy:.4f}")
    
    return accuracy

def test_prediction():
    """
    Test model prediction
    """
    print("Testing model prediction...")
    
    signature_model = SignatureModel()
    
    # Create dummy test images
    img1 = np.random.rand(256, 128, 1).astype(np.float32)
    img2 = np.random.rand(256, 128, 1).astype(np.float32)
    
    # Extract features
    features1 = signature_model.extract_features(img1)
    features2 = signature_model.extract_features(img2)
    
    # Predict
    is_genuine, confidence = signature_model.predict(features1, features2)
    
    print(f"Prediction: {'Genuine' if is_genuine else 'Forged'}")
    print(f"Confidence: {confidence:.4f}")

def main():
    """
    Main training function
    """
    import argparse
    
    parser = argparse.ArgumentParser(description='Train signature verification model')
    parser.add_argument('--custom-data', action='store_true', help='Use custom training data')
    parser.add_argument('--data-dir', type=str, default='../data', help='Path to training data')
    parser.add_argument('--epochs', type=int, default=50, help='Number of training epochs')
    parser.add_argument('--evaluate', action='store_true', help='Evaluate model')
    parser.add_argument('--test', action='store_true', help='Test predictions')
    
    args = parser.parse_args()
    
    if args.evaluate:
        evaluate_model()
    elif args.test:
        test_prediction()
    else:
        success = train_model(
            use_custom_data=args.custom_data,
            data_dir=args.data_dir,
            epochs=args.epochs
        )
        
        if success:
            print("\n✓ Training completed successfully!")
            print("\nNext steps:")
            print("1. Run evaluate with: python train.py --evaluate")
            print("2. Run predictions with: python train.py --test")
            print("3. Start the Flask server: python app.py")
        else:
            print("\n✗ Training failed!")
            sys.exit(1)

if __name__ == '__main__':
    main()
