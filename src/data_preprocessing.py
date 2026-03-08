import os
import numpy as np
import cv2
from sklearn.model_selection import train_test_split
from tensorflow.keras.utils import to_categorical
from tensorflow.keras.preprocessing.image import ImageDataGenerator

class DataPreprocessor:
    def __init__(self, data_dir, img_size=(224, 224)):
        self.data_dir = data_dir
        self.img_size = img_size
        self.class_names = []
        
    def load_data(self):
        images = []
        labels = []
        stage_labels = []
        
        # Expected structure: data/lung_colon_image_set/lung_image_sets/
        lung_types = {
            'lung_aca': {'label': 1, 'stage': 2},  # Adenocarcinoma - Stage II-III
            'lung_scc': {'label': 1, 'stage': 3},  # Squamous Cell Carcinoma - Stage III-IV
            'lung_n': {'label': 0, 'stage': 0}     # Normal - No cancer
        }
        
        for lung_type, info in lung_types.items():
            type_path = os.path.join(self.data_dir, lung_type)
            if not os.path.exists(type_path):
                print(f"Warning: {type_path} not found")
                continue
                
            print(f"Loading {lung_type} images...")
            for img_name in os.listdir(type_path):
                img_path = os.path.join(type_path, img_name)
                img = cv2.imread(img_path)
                if img is not None:
                    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                    img = cv2.resize(img, self.img_size)
                    images.append(img)
                    labels.append(info['label'])
                    stage_labels.append(info['stage'])
        
        images = np.array(images, dtype='float32') / 255.0
        labels = np.array(labels)
        stage_labels = np.array(stage_labels)
        
        print(f"Loaded {len(images)} images")
        return images, labels, stage_labels
    
    def split_data(self, images, labels, stage_labels, test_size=0.2, val_size=0.1):
        X_train, X_test, y_train, y_test, s_train, s_test = train_test_split(
            images, labels, stage_labels, test_size=test_size, random_state=42, stratify=labels
        )
        
        X_train, X_val, y_train, y_val, s_train, s_val = train_test_split(
            X_train, y_train, s_train, test_size=val_size, random_state=42, stratify=y_train
        )
        
        return (X_train, y_train, s_train), (X_val, y_val, s_val), (X_test, y_test, s_test)
    
    def get_data_augmentation(self):
        return ImageDataGenerator(
            rotation_range=20,
            width_shift_range=0.2,
            height_shift_range=0.2,
            horizontal_flip=True,
            vertical_flip=True,
            zoom_range=0.2,
            shear_range=0.1,
            fill_mode='nearest'
        )
