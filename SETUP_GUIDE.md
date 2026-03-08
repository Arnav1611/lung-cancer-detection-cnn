# Lung Cancer Detection - Setup and Usage Guide

## Overview
This project uses deep learning (CNN) to detect lung cancer from histopathological images and predict cancer stages. The model performs two tasks:
1. **Cancer Detection**: Binary classification (Normal vs Cancer)
2. **Stage Prediction**: Multi-class classification (No Cancer, Stage I, Stage II-III, Stage III-IV)

## Prerequisites
- Python 3.8 or higher
- pip package manager
- 8GB+ RAM recommended
- GPU (optional but recommended for faster training)

## Installation Steps

### 1. Clone/Download the Project
```bash
cd lung-cancer-detection
```

### 2. Create Virtual Environment (Recommended)
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Download Dataset
1. Go to: https://www.kaggle.com/datasets/andrewmvd/lung-and-colon-cancer-histopathological-images
2. Download the dataset (requires Kaggle account)
3. Extract the downloaded file
4. Place the extracted folder in the project directory as `data/lung_colon_image_set/`

Expected structure:
```
data/
└── lung_colon_image_set/
    └── lung_image_sets/
        ├── lung_aca/     # Adenocarcinoma images
        ├── lung_scc/     # Squamous Cell Carcinoma images
        └── lung_n/       # Normal tissue images
```

## Usage

### Training the Model

#### Basic Training (Custom CNN)
```bash
python main.py --mode train --epochs 50 --batch_size 32
```

#### Transfer Learning (ResNet50)
```bash
python main.py --mode train --use_transfer_learning --epochs 30 --batch_size 16
```

#### Custom Data Directory
```bash
python main.py --mode train --data_dir path/to/your/data --model_dir my_models
```

### Making Predictions

#### Single Image Prediction
```bash
python main.py --mode predict --image_path path/to/image.jpeg --model_path models/best_model.h5
```

#### Example Output
```
==================================================
PREDICTION RESULTS
==================================================

Image: test_image.jpeg

Cancer Detection: Cancer Detected
Confidence: 95.23%

Probabilities:
  Normal: 4.77%
  Cancer Detected: 95.23%

Stage Prediction: Stage II-III
Confidence: 78.45%

Probabilities:
  No Cancer: 5.12%
  Stage I: 8.23%
  Stage II-III: 78.45%
  Stage III-IV: 8.20%
```

## Model Architecture

### Custom CNN
- 4 Convolutional blocks with batch normalization
- MaxPooling and Dropout for regularization
- Global Average Pooling
- 2 Dense layers (512, 256 neurons)
- Dual output heads for cancer detection and staging

### Transfer Learning Option
- Pre-trained ResNet50 base
- Custom classification heads
- Fine-tuning capability

## Training Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| epochs | 50 | Number of training epochs |
| batch_size | 32 | Batch size for training |
| learning_rate | 0.001 | Initial learning rate |
| img_size | 224x224 | Input image dimensions |

## Data Augmentation
The model uses the following augmentation techniques:
- Rotation (±20°)
- Width/Height shift (±20%)
- Horizontal and vertical flips
- Zoom (±20%)
- Shear transformation

## Model Outputs

### Saved Files
After training, the following files are created in the `models/` directory:
- `best_model.h5` - Best model based on validation accuracy
- `final_model.h5` - Final model after all epochs
- `training_history.png` - Training/validation curves
- `evaluation_results.png` - Confusion matrices and ROC curves

### Prediction Output
Predictions are saved as JSON files with:
- Cancer detection class and confidence
- Stage prediction class and confidence
- Probability distributions for all classes

## Performance Metrics
The model is evaluated using:
- Accuracy
- Confusion Matrix
- ROC Curve and AUC
- Classification Report (Precision, Recall, F1-Score)

## Troubleshooting

### Out of Memory Error
- Reduce batch size: `--batch_size 16` or `--batch_size 8`
- Use transfer learning with frozen layers

### Dataset Not Found
- Verify the data directory structure matches the expected format
- Check that images are in the correct subdirectories

### Low Accuracy
- Increase training epochs: `--epochs 100`
- Try transfer learning: `--use_transfer_learning`
- Ensure dataset is properly balanced

## Advanced Usage

### Jupyter Notebook
Explore the dataset using the provided notebook:
```bash
jupyter notebook notebooks/exploratory_analysis.ipynb
```

### Custom Model Modifications
Edit `src/model.py` to:
- Change network architecture
- Add more layers
- Experiment with different base models

### Hyperparameter Tuning
Modify training parameters in `src/train.py`:
- Learning rate schedules
- Optimizer settings
- Loss weights for multi-task learning

## Citation
Dataset: Borkowski AA, Bui MM, Thomas LB, Wilson CP, DeLand LA, Mastorides SM. Lung and Colon Cancer Histopathological Image Dataset (LC25000). arXiv:1912.12142v1 [eess.IV], 2019.

## License
This project is for educational and research purposes.
