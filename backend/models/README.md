# Pre-trained Models Directory

This directory stores the machine learning model files.

## Location of Models

- **Main Model**: `signature_model.h5` (TensorFlow/Keras format)

## How to Generate Model

The model will be automatically created on first run. To train a custom model:

```bash
cd backend
python train.py
```

This will:
1. Create training data (or use custom data if provided)
2. Build CNN model
3. Train for specified epochs
4. Save model to `signature_model.h5`

## Model Details

- **Framework**: TensorFlow/Keras
- **Format**: HDF5 (.h5)
- **Input Size**: 256x128 pixels (grayscale)
- **Output**: 32-dimensional feature vector
- **Architecture**: 3 Conv blocks + Dense layers

## Files

```
models/
├── signature_model.h5      # Main trained model
├── model_config.json       # Model configuration (optional)
└── training_history.json   # Training metrics (optional)
```

## Usage

The model is loaded automatically by:
```python
from src.signature_model import SignatureModel
model = SignatureModel()
```

## Pre-trained Model

To use a pre-trained model:
1. Place `signature_model.h5` in this directory
2. System will automatically load it

## Custom Training

For production, train on real signature data:

```bash
python train.py --custom-data --data-dir ../data --epochs 100
```

---

**Note**: Models are large files and not tracked in git. Generate them locally.
