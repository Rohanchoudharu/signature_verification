# Placeholder for data files

This directory should contain training data in the following structure:

## Structure
```
data/
├── .gitkeep
├── genuine/
│   └── *.png
└── forged/
    └── *.png
```

## Usage

1. Create `genuine/` folder for authentic signatures
2. Create `forged/` folder for forged signatures
3. Place PNG images in respective folders
4. Run: `python backend/train.py --custom-data --data-dir ../data`

## Format

- File format: PNG
- Image size: Minimum 256x128 pixels (will be resized)
- Grayscale or color (will be converted to grayscale)

## Example

```bash
# Create directories
mkdir -p genuine forged

# Add your training images
# cp /path/to/genuine/*.png genuine/
# cp /path/to/forged/*.png forged/
```

## Note

For testing, the system can generate dummy data automatically.
