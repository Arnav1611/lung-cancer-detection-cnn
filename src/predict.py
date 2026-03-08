import numpy as np
import cv2
from tensorflow import keras

class Predictor:
    def __init__(self, model_path):
        self.model = keras.models.load_model(model_path)
        self.img_size = (224, 224)
        self.cancer_classes = ['Normal', 'Cancer Detected']
        self.stage_classes = ['No Cancer', 'Stage I', 'Stage II-III', 'Stage III-IV']
        
    def preprocess_image(self, image_path):
        """Preprocess a single image for prediction"""
        img = cv2.imread(image_path)
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        img = cv2.resize(img, self.img_size)
        img = img.astype('float32') / 255.0
        img = np.expand_dims(img, axis=0)
        return img
    
    def predict(self, image_path):
        """Predict cancer detection and stage for a single image"""
        img = self.preprocess_image(image_path)
        cancer_pred, stage_pred = self.model.predict(img)
        
        cancer_class = np.argmax(cancer_pred[0])
        cancer_confidence = cancer_pred[0][cancer_class]
        
        stage_class = np.argmax(stage_pred[0])
        stage_confidence = stage_pred[0][stage_class]
        
        result = {
            'cancer_detection': {
                'class': self.cancer_classes[cancer_class],
                'confidence': float(cancer_confidence),
                'probabilities': {
                    self.cancer_classes[i]: float(cancer_pred[0][i]) 
                    for i in range(len(self.cancer_classes))
                }
            },
            'stage_prediction': {
                'class': self.stage_classes[stage_class],
                'confidence': float(stage_confidence),
                'probabilities': {
                    self.stage_classes[i]: float(stage_pred[0][i]) 
                    for i in range(len(self.stage_classes))
                }
            }
        }
        
        return result
    
    def predict_batch(self, image_paths):
        """Predict for multiple images"""
        results = []
        for img_path in image_paths:
            result = self.predict(img_path)
            results.append(result)
        return results
