import os
import numpy as np
import matplotlib.pyplot as plt
from tensorflow import keras
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau
from src.data_preprocessing import DataPreprocessor
from src.model import LungCancerCNN
from src.utils import plot_training_history, evaluate_model

class Trainer:
    def __init__(self, data_dir, model_dir='models', use_transfer_learning=False):
        self.data_dir = data_dir
        self.model_dir = model_dir
        self.use_transfer_learning = use_transfer_learning
        os.makedirs(model_dir, exist_ok=True)
        
    def train(self, epochs=50, batch_size=32):
        print("Loading and preprocessing data...")
        preprocessor = DataPreprocessor(self.data_dir)
        images, labels, stage_labels = preprocessor.load_data()
        
        print("Splitting data...")
        train_data, val_data, test_data = preprocessor.split_data(images, labels, stage_labels)
        X_train, y_train, s_train = train_data
        X_val, y_val, s_val = val_data
        X_test, y_test, s_test = test_data
        
        print(f"Train samples: {len(X_train)}")
        print(f"Validation samples: {len(X_val)}")
        print(f"Test samples: {len(X_test)}")
        
        #model
        print("Building model...")
        cnn = LungCancerCNN(input_shape=(224, 224, 3))
        
        if self.use_transfer_learning:
            model = cnn.build_transfer_learning_model(base_model='resnet50')
        else:
            model = cnn.build_custom_cnn()
        
        model = cnn.compile_model(model)
        model.summary()
        
        # Callbacks
        callbacks = [
            ModelCheckpoint(
                os.path.join(self.model_dir, 'best_model.h5'),
                monitor='val_cancer_detection_accuracy',
                save_best_only=True,
                mode='max',
                verbose=1
            ),
            EarlyStopping(
                monitor='val_loss',
                patience=10,
                restore_best_weights=True,
                verbose=1
            ),
            ReduceLROnPlateau(
                monitor='val_loss',
                factor=0.5,
                patience=5,
                min_lr=1e-7,
                verbose=1
            )
        ]
        
        # Data augmentation
        datagen = preprocessor.get_data_augmentation()
        
        print("Starting training...")
        history = model.fit(
            datagen.flow(X_train, {'cancer_detection': y_train, 'stage_prediction': s_train}, 
                        batch_size=batch_size),
            validation_data=(X_val, {'cancer_detection': y_val, 'stage_prediction': s_val}),
            epochs=epochs,
            callbacks=callbacks,
            verbose=1
        )
        
        # Save final model
        model.save(os.path.join(self.model_dir, 'final_model.h5'))
        print(f"Model saved to {self.model_dir}")
        
        # Plot training history
        plot_training_history(history, save_path=os.path.join(self.model_dir, 'training_history.png'))
        
        # Evaluate on test set
        print("\nEvaluating on test set...")
        evaluate_model(model, X_test, y_test, s_test, 
                      save_path=os.path.join(self.model_dir, 'evaluation_results.png'))
        
        return model, history
