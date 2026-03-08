# Configuration file for Lung Cancer Detection project

# Data Configuration
DATA_CONFIG = {
    'data_dir': 'data/lung_colon_image_set/lung_image_sets',
    'img_size': (224, 224),
    'test_size': 0.2,
    'val_size': 0.1,
    'random_state': 42
}

# Model Configuration
MODEL_CONFIG = {
    'num_classes': 2,  # Normal, Cancer
    'num_stages': 4,   # No Cancer, Stage I, Stage II-III, Stage III-IV
    'use_transfer_learning': False,
    'base_model': 'resnet50'  # Options: 'resnet50', 'efficientnet'
}

# Training Configuration
TRAINING_CONFIG = {
    'epochs': 50,
    'batch_size': 32,
    'learning_rate': 0.001,
    'early_stopping_patience': 10,
    'reduce_lr_patience': 5,
    'reduce_lr_factor': 0.5,
    'min_lr': 1e-7
}

# Data Augmentation Configuration
AUGMENTATION_CONFIG = {
    'rotation_range': 20,
    'width_shift_range': 0.2,
    'height_shift_range': 0.2,
    'horizontal_flip': True,
    'vertical_flip': True,
    'zoom_range': 0.2,
    'shear_range': 0.1,
    'fill_mode': 'nearest'
}

# Loss Weights for Multi-task Learning
LOSS_WEIGHTS = {
    'cancer_detection': 1.0,
    'stage_prediction': 0.5
}

# Class Names
CLASS_NAMES = {
    'cancer': ['Normal', 'Cancer Detected'],
    'stage': ['No Cancer', 'Stage I', 'Stage II-III', 'Stage III-IV']
}

# Lung Type Mapping
LUNG_TYPE_MAPPING = {
    'lung_aca': {'label': 1, 'stage': 2, 'name': 'Adenocarcinoma'},
    'lung_scc': {'label': 1, 'stage': 3, 'name': 'Squamous Cell Carcinoma'},
    'lung_n': {'label': 0, 'stage': 0, 'name': 'Normal'}
}

# Paths
PATHS = {
    'model_dir': 'models',
    'best_model': 'models/best_model.h5',
    'final_model': 'models/final_model.h5',
    'training_history': 'models/training_history.png',
    'evaluation_results': 'models/evaluation_results.png'
}
