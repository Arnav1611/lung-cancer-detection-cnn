# Lung Cancer Detection and Staging - Technical Documentation

## Project Overview

This project implements a deep learning solution for detecting lung cancer from histopathological images and predicting cancer stages using Convolutional Neural Networks (CNN).

### Key Features
- **Dual-task Learning**: Simultaneous cancer detection and stage prediction
- **Multiple Architectures**: Custom CNN and transfer learning options
- **Data Augmentation**: Robust training with image transformations
- **Comprehensive Evaluation**: Multiple metrics and visualizations
- **Easy-to-use Interface**: Command-line and interactive modes

## Architecture Details

### Custom CNN Architecture

```
Input (224x224x3)
    ↓
Conv2D(32) → BatchNorm → MaxPool → Dropout(0.25)
    ↓
Conv2D(64) → BatchNorm → MaxPool → Dropout(0.25)
    ↓
Conv2D(128) → BatchNorm → MaxPool → Dropout(0.3)
    ↓
Conv2D(256) → BatchNorm → MaxPool → Dropout(0.3)
    ↓
GlobalAveragePooling2D
    ↓
Dense(512) → BatchNorm → Dropout(0.5)
    ↓
Dense(256) → BatchNorm → Dropout(0.5)
    ↓
    ├─→ Cancer Detection (2 classes)
    └─→ Stage Prediction (4 classes)
```

### Transfer Learning Architecture

```
Input (224x224x3)
    ↓
ResNet50/EfficientNetB0 (Pre-trained, Frozen)
    ↓
GlobalAveragePooling2D
    ↓
Dense(512) → BatchNorm → Dropout(0.5)
    ↓
Dense(256) → BatchNorm → Dropout(0.5)
    ↓
    ├─→ Cancer Detection (2 classes)
    └─→ Stage Prediction (4 classes)
```

## Dataset Information

### Source
Kaggle: Lung and Colon Cancer Histopathological Images (LC25000)

### Classes
1. **lung_aca**: Lung Adenocarcinoma (Cancer - Stage II-III)
2. **lung_scc**: Lung Squamous Cell Carcinoma (Cancer - Stage III-IV)
3. **lung_n**: Normal Lung Tissue (No Cancer)

### Image Specifications
- Format: JPEG
- Size: 768x768 pixels (resized to 224x224 for training)
- Color: RGB
- Total Images: ~15,000

## Training Process

### Data Split
- Training: 72%
- Validation: 8%
- Testing: 20%

### Data Augmentation
- Rotation: ±20 degrees
- Width/Height Shift: ±20%
- Horizontal Flip: Yes
- Vertical Flip: Yes
- Zoom: ±20%
- Shear: ±10%

### Loss Function
Multi-task learning with weighted losses:
- Cancer Detection: Sparse Categorical Crossentropy (weight: 1.0)
- Stage Prediction: Sparse Categorical Crossentropy (weight: 0.5)

### Optimizer
Adam optimizer with:
- Initial learning rate: 0.001
- Learning rate reduction on plateau (factor: 0.5, patience: 5)
- Minimum learning rate: 1e-7

### Callbacks
1. **ModelCheckpoint**: Save best model based on validation accuracy
2. **EarlyStopping**: Stop training if no improvement (patience: 10)
3. **ReduceLROnPlateau**: Reduce learning rate when stuck

## Evaluation Metrics

### Cancer Detection
- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC
- Confusion Matrix

### Stage Prediction
- Accuracy
- Precision (per class)
- Recall (per class)
- F1-Score (per class)
- Confusion Matrix

## File Structure

```
lung-cancer-detection/
├── data/                          # Dataset directory
│   └── lung_colon_image_set/
│       └── lung_image_sets/
│           ├── lung_aca/
│           ├── lung_scc/
│           └── lung_n/
├── models/                        # Saved models and results
│   ├── best_model.h5
│   ├── final_model.h5
│   ├── training_history.png
│   └── evaluation_results.png
├── notebooks/                     # Jupyter notebooks
│   └── exploratory_analysis.ipynb
├── src/                          # Source code
│   ├── __init__.py
│   ├── data_preprocessing.py     # Data loading and augmentation
│   ├── model.py                  # CNN architectures
│   ├── train.py                  # Training logic
│   ├── predict.py                # Prediction logic
│   └── utils.py                  # Utility functions
├── config.py                     # Configuration settings
├── main.py                       # Main execution script
├── quick_start.py                # Interactive interface
├── test_model.py                 # Model testing script
├── requirements.txt              # Python dependencies
├── Dockerfile                    # Docker configuration
├── docker-compose.yml            # Docker Compose setup
├── README.md                     # Project overview
├── SETUP_GUIDE.md               # Setup instructions
└── PROJECT_DOCUMENTATION.md      # This file
```

## API Reference

### DataPreprocessor Class
```python
from src.data_preprocessing import DataPreprocessor

preprocessor = DataPreprocessor(data_dir, img_size=(224, 224))
images, labels, stage_labels = preprocessor.load_data()
train_data, val_data, test_data = preprocessor.split_data(images, labels, stage_labels)
datagen = preprocessor.get_data_augmentation()
```

### LungCancerCNN Class
```python
from src.model import LungCancerCNN

cnn = LungCancerCNN(input_shape=(224, 224, 3))
model = cnn.build_custom_cnn()
# OR
model = cnn.build_transfer_learning_model(base_model='resnet50')
model = cnn.compile_model(model, learning_rate=0.001)
```

### Trainer Class
```python
from src.train import Trainer

trainer = Trainer(data_dir, model_dir='models', use_transfer_learning=False)
model, history = trainer.train(epochs=50, batch_size=32)
```

### Predictor Class
```python
from src.predict import Predictor

predictor = Predictor(model_path='models/best_model.h5')
result = predictor.predict(image_path='test_image.jpeg')
```

## Performance Optimization

### For Limited Resources
1. Reduce batch size: `--batch_size 16` or `--batch_size 8`
2. Use transfer learning with frozen layers
3. Reduce image size in config.py
4. Use mixed precision training (add to model.py)

### For Better Accuracy
1. Increase epochs: `--epochs 100`
2. Use transfer learning: `--use_transfer_learning`
3. Fine-tune pre-trained layers after initial training
4. Ensemble multiple models
5. Use test-time augmentation

## Common Issues and Solutions

### Issue: CUDA Out of Memory
**Solution**: Reduce batch size or use CPU-only mode

### Issue: Low Validation Accuracy
**Solution**: 
- Increase training data
- Add more augmentation
- Try transfer learning
- Adjust learning rate

### Issue: Overfitting
**Solution**:
- Increase dropout rates
- Add more data augmentation
- Use early stopping
- Reduce model complexity

### Issue: Class Imbalance
**Solution**:
- Use class weights in loss function
- Oversample minority class
- Use focal loss

## Future Enhancements

1. **Multi-class Stage Classification**: More granular stage predictions
2. **Attention Mechanisms**: Visualize which regions influence predictions
3. **Ensemble Methods**: Combine multiple models for better accuracy
4. **Web Interface**: Deploy as web application
5. **Mobile App**: Create mobile version for point-of-care use
6. **Explainability**: Add Grad-CAM for interpretability
7. **Real-time Processing**: Optimize for real-time inference

## References

1. Borkowski AA, Bui MM, Thomas LB, Wilson CP, DeLand LA, Mastorides SM. 
   "Lung and Colon Cancer Histopathological Image Dataset (LC25000)." 
   arXiv:1912.12142v1 [eess.IV], 2019.

2. He K, Zhang X, Ren S, Sun J. 
   "Deep Residual Learning for Image Recognition." 
   CVPR 2016.

3. Tan M, Le QV. 
   "EfficientNet: Rethinking Model Scaling for Convolutional Neural Networks." 
   ICML 2019.

## License

This project is intended for educational and research purposes only. 
Medical decisions should not be made based solely on this model's predictions.

## Contact

For questions or contributions, please open an issue on the project repository.
