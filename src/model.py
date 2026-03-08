import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers, models
from tensorflow.keras.applications import ResNet50, EfficientNetB0

class LungCancerCNN:
    def __init__(self, input_shape=(224, 224, 3), num_classes=2, num_stages=4):
        self.input_shape = input_shape
        self.num_classes = num_classes
        self.num_stages = num_stages
        
    def build_custom_cnn(self):
        """Build custom CNN architecture"""
        inputs = layers.Input(shape=self.input_shape)
        
        # Convolutional blocks
        x = layers.Conv2D(32, (3, 3), activation='relu', padding='same')(inputs)
        x = layers.BatchNormalization()(x)
        x = layers.MaxPooling2D((2, 2))(x)
        x = layers.Dropout(0.25)(x)
        
        x = layers.Conv2D(64, (3, 3), activation='relu', padding='same')(x)
        x = layers.BatchNormalization()(x)
        x = layers.MaxPooling2D((2, 2))(x)
        x = layers.Dropout(0.25)(x)
        
        x = layers.Conv2D(128, (3, 3), activation='relu', padding='same')(x)
        x = layers.BatchNormalization()(x)
        x = layers.MaxPooling2D((2, 2))(x)
        x = layers.Dropout(0.3)(x)
        
        x = layers.Conv2D(256, (3, 3), activation='relu', padding='same')(x)
        x = layers.BatchNormalization()(x)
        x = layers.MaxPooling2D((2, 2))(x)
        x = layers.Dropout(0.3)(x)
        
        # Global pooling
        x = layers.GlobalAveragePooling2D()(x)
        
        # Dense layers
        x = layers.Dense(512, activation='relu')(x)
        x = layers.BatchNormalization()(x)
        x = layers.Dropout(0.5)(x)
        
        x = layers.Dense(256, activation='relu')(x)
        x = layers.BatchNormalization()(x)
        x = layers.Dropout(0.5)(x)
        
        # Output heads
        cancer_output = layers.Dense(self.num_classes, activation='softmax', name='cancer_detection')(x)
        stage_output = layers.Dense(self.num_stages, activation='softmax', name='stage_prediction')(x)
        
        model = models.Model(inputs=inputs, outputs=[cancer_output, stage_output])
        return model
    
    def build_transfer_learning_model(self, base_model='resnet50'):
        """Build model using transfer learning"""
        inputs = layers.Input(shape=self.input_shape)
        
        # Load pre-trained base model
        if base_model == 'resnet50':
            base = ResNet50(weights='imagenet', include_top=False, input_tensor=inputs)
        elif base_model == 'efficientnet':
            base = EfficientNetB0(weights='imagenet', include_top=False, input_tensor=inputs)
        else:
            raise ValueError(f"Unknown base model: {base_model}")
        
        # Freeze base model layers
        base.trainable = False
        
        # Add custom layers
        x = layers.GlobalAveragePooling2D()(base.output)
        x = layers.Dense(512, activation='relu')(x)
        x = layers.BatchNormalization()(x)
        x = layers.Dropout(0.5)(x)
        
        x = layers.Dense(256, activation='relu')(x)
        x = layers.BatchNormalization()(x)
        x = layers.Dropout(0.5)(x)
        
        # Output heads
        cancer_output = layers.Dense(self.num_classes, activation='softmax', name='cancer_detection')(x)
        stage_output = layers.Dense(self.num_stages, activation='softmax', name='stage_prediction')(x)
        
        model = models.Model(inputs=inputs, outputs=[cancer_output, stage_output])
        return model
    
    def compile_model(self, model, learning_rate=0.001):
        """Compile the model with appropriate loss functions and metrics"""
        model.compile(
            optimizer=keras.optimizers.Adam(learning_rate=learning_rate),
            loss={
                'cancer_detection': 'sparse_categorical_crossentropy',
                'stage_prediction': 'sparse_categorical_crossentropy'
            },
            loss_weights={
                'cancer_detection': 1.0,
                'stage_prediction': 0.5
            },
            metrics={
                'cancer_detection': ['accuracy'],
                'stage_prediction': ['accuracy']
            }
        )
        return model
