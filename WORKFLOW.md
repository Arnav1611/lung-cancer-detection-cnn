# Lung Cancer Detection - Workflow Diagram

## Complete Workflow

```
┌─────────────────────────────────────────────────────────────┐
│                    SETUP PHASE                              │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
        ┌──────────────────────────────────────┐
        │  1. Install Dependencies             │
        │     pip install -r requirements.txt  │
        └──────────────────────────────────────┘
                            │
                            ▼
        ┌──────────────────────────────────────┐
        │  2. Download Dataset                 │
        │     python download_dataset.py       │
        │     OR manual download from Kaggle   │
        └──────────────────────────────────────┘
                            │
                            ▼
        ┌──────────────────────────────────────┐
        │  3. Verify Setup                     │
        │     python test_model.py             │
        └──────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                   TRAINING PHASE                            │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
        ┌──────────────────────────────────────┐
        │  Data Loading & Preprocessing        │
        │  • Load images from 3 categories     │
        │  • Resize to 224x224                 │
        │  • Normalize pixel values            │
        │  • Split: Train/Val/Test             │
        └──────────────────────────────────────┘
                            │
                            ▼
        ┌──────────────────────────────────────┐
        │  Data Augmentation                   │
        │  • Rotation (±20°)                   │
        │  • Shift (±20%)                      │
        │  • Flip (H/V)                        │
        │  • Zoom (±20%)                       │
        └──────────────────────────────────────┘
                            │
                            ▼
        ┌──────────────────────────────────────┐
        │  Model Building                      │
        │  ┌────────────┬──────────────────n ┐   │
        │  │ Custom CNN │ Transfer Learning│   │
        │  │ (Scratch)  │ (ResNet50)       │   │
        │  └────────────┴──────────────────┘   │
        └──────────────────────────────────────┘
                            │
                            ▼
        ┌──────────────────────────────────────┐
        │  Training Loop                       │
        │  • Forward pass                      │
        │  • Calculate loss (dual-task)        │
        │  • Backpropagation                   │
        │  • Update weights                    │
        │  • Validate on val set               │
        └──────────────────────────────────────┘
                            │
                            ▼
        ┌──────────────────────────────────────┐
        │  Model Checkpointing                 │
        │  • Save best model                   │
        │  • Early stopping if needed          │
        │  • Learning rate reduction           │
        └──────────────────────────────────────┘
                            │
                            ▼
        ┌──────────────────────────────────────┐
        │  Evaluation                          │
        │  • Test set performance              │
        │  • Confusion matrices                │
        │  • ROC curves                        │
        │  • Classification reports            │
        └──────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                  PREDICTION PHASE                           │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
        ┌──────────────────────────────────────┐
        │  Load Trained Model                  │
        │  models/best_model.h5                │
        └──────────────────────────────────────┘
                            │
                            ▼
        ┌──────────────────────────────────────┐
        │  Preprocess Input Image              │
        │  • Resize to 224x224                 │
        │  • Normalize                         │
        │  • Convert to array                  │
        └──────────────────────────────────────┘
                            │
                            ▼
        ┌──────────────────────────────────────┐
        │  Model Inference                     │
        │  ┌────────────────────────────────┐  │
        │  │  Dual Output Prediction        │  │
        │  │  ├─ Cancer Detection           │  │
        │  │  │   (Normal / Cancer)         │  │
        │  │  └─ Stage Prediction           │  │
        │  │      (0 / I / II-III / III-IV) │  │
        │  └────────────────────────────────┘  │
        └──────────────────────────────────────┘
                            │
                            ▼
        ┌──────────────────────────────────────┐
        │  Results Output                      │
        │  • Display predictions               │
        │  • Show confidence scores            │
        │  • Save to JSON file                 │
        └──────────────────────────────────────┘
```

## Data Flow

```
Histopathological Images
         │
         ├─ lung_aca (Adenocarcinoma)      → Label: 1, Stage: 2
         ├─ lung_scc (Squamous Cell)       → Label: 1, Stage: 3
         └─ lung_n (Normal)                → Label: 0, Stage: 0
         │
         ▼
   Preprocessing
         │
         ├─ Resize: 768x768 → 224x224
         ├─ Normalize: [0-255] → [0-1]
         └─ Augmentation (training only)
         │
         ▼
   CNN Model
         │
         ├─ Convolutional Layers (Feature Extraction)
         ├─ Pooling Layers (Dimensionality Reduction)
         ├─ Dense Layers (Classification)
         │
         ▼
   Dual Outputs
         │
         ├─ Cancer Detection → [Normal, Cancer]
         └─ Stage Prediction → [No Cancer, I, II-III, III-IV]
```

## Model Architecture Flow

```
Input Image (224x224x3)
         │
         ▼
┌─────────────────┐
│  Conv Block 1   │  32 filters
│  BatchNorm      │
│  MaxPool        │
│  Dropout 0.25   │
└─────────────────┘
         │
         ▼
┌─────────────────┐
│  Conv Block 2   │  64 filters
│  BatchNorm      │
│  MaxPool        │
│  Dropout 0.25   │
└─────────────────┘
         │
         ▼
┌─────────────────┐
│  Conv Block 3   │  128 filters
│  BatchNorm      │
│  MaxPool        │
│  Dropout 0.30   │
└─────────────────┘
         │
         ▼
┌─────────────────┐
│  Conv Block 4   │  256 filters
│  BatchNorm      │
│  MaxPool        │
│  Dropout 0.30   │
└─────────────────┘
         │
         ▼
┌─────────────────┐
│  Global Avg     │
│  Pooling        │
└─────────────────┘
         │
         ▼
┌─────────────────┐
│  Dense 512      │
│  BatchNorm      │
│  Dropout 0.50   │
└─────────────────┘
         │
         ▼
┌─────────────────┐
│  Dense 256      │
│  BatchNorm      │
│  Dropout 0.50   │
└─────────────────┘
         │
         ├──────────────────┬──────────────────┐
         ▼                  ▼                  ▼
┌─────────────────┐  ┌─────────────────┐
│ Cancer Output   │  │  Stage Output   │
│   (2 classes)   │  │   (4 classes)   │
│   Softmax       │  │   Softmax       │
└─────────────────┘  └─────────────────┘
```

## Usage Paths

### Path 1: Quick Start (Interactive)
```
python quick_start.py
  → Select option from menu
  → Follow prompts
  → Get results
```

### Path 2: Direct Training
```
python main.py --mode train --epochs 50
  → Model trains automatically
  → Results saved to models/
```

### Path 3: Direct Prediction
```
python main.py --mode predict --image_path image.jpeg
  → Load trained model
  → Predict and display results
```

### Path 4: Jupyter Notebook
```
jupyter notebook notebooks/exploratory_analysis.ipynb
  → Explore dataset
  → Visualize samples
  → Analyze statistics
```

## File Dependencies

```
main.py
  ├─ src/train.py
  │   ├─ src/data_preprocessing.py
  │   ├─ src/model.py
  │   └─ src/utils.py
  └─ src/predict.py
      └─ src/model.py

config.py (used by all modules)
```

## Output Files Generated

```
Training:
  models/
    ├─ best_model.h5              (Best performing model)
    ├─ final_model.h5             (Final epoch model)
    ├─ training_history.png       (Loss/accuracy curves)
    └─ evaluation_results.png     (Confusion matrices, ROC)

Prediction:
  <image_name>_prediction.json    (Prediction results)
```
