# Quick Reference Guide

## Installation (One-time Setup)
```bash
# Install dependencies
pip install -r requirements.txt

# Download dataset (simple method)
python download_simple.py

# Note the dataset path shown, then either:
# - Update config.py with the path, OR
# - Use --data_dir argument when training
```

## Quick Commands

### Test System
```bash
python test_model.py
```

### Interactive Mode
```bash
python quick_start.py
```

### Train Model
```bash
# Basic training
python main.py --mode train

# With custom parameters
python main.py --mode train --epochs 100 --batch_size 16

# Transfer learning
python main.py --mode train --use_transfer_learning --epochs 30
```

### Make Predictions
```bash
python main.py --mode predict --image_path path/to/image.jpeg
```

## Expected Output Classes

### Cancer Detection
- **Normal**: No cancer detected
- **Cancer Detected**: Cancer present

### Stage Prediction
- **No Cancer**: Healthy tissue
- **Stage I**: Early stage cancer
- **Stage II-III**: Adenocarcinoma (moderate)
- **Stage III-IV**: Squamous Cell Carcinoma (advanced)

## File Locations

### Input
- Dataset: `data/lung_colon_image_set/lung_image_sets/`

### Output
- Best Model: `models/best_model.h5`
- Training Plots: `models/training_history.png`
- Evaluation: `models/evaluation_results.png`
- Predictions: `<image_name>_prediction.json`

## Common Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| --epochs | 50 | Training epochs |
| --batch_size | 32 | Batch size |
| --data_dir | data/... | Dataset path |
| --model_dir | models | Model save path |
| --use_transfer_learning | False | Use ResNet50 |

## Troubleshooting Quick Fixes

### Out of Memory
```bash
python main.py --mode train --batch_size 8
```

### Dataset Not Found
Check: `data/lung_colon_image_set/lung_image_sets/` exists

### Model Not Found
Train first: `python main.py --mode train`

## Performance Tips

### Faster Training
- Use GPU if available
- Increase batch size (if memory allows)
- Use transfer learning

### Better Accuracy
- More epochs: `--epochs 100`
- Transfer learning: `--use_transfer_learning`
- Ensure balanced dataset

## Docker Usage

```bash
# Build and run
docker-compose up -d

# Enter container
docker exec -it lung_cancer_cnn bash

# Train inside container
python main.py --mode train
```

## Project Structure at a Glance

```
├── src/              # Source code
├── data/             # Dataset (download separately)
├── models/           # Saved models
├── notebooks/        # Jupyter notebooks
├── main.py           # Main script
├── quick_start.py    # Interactive mode
└── test_model.py     # System test
```

## Need Help?

1. Read: `SETUP_GUIDE.md` for detailed setup
2. Read: `PROJECT_DOCUMENTATION.md` for technical details
3. Run: `python test_model.py` to verify setup
4. Run: `python quick_start.py` for interactive mode
