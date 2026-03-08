"""
Test script to verify model architecture and basic functionality
Run this before training to ensure everything is set up correctly
"""

import numpy as np
from src.model import LungCancerCNN
from src.data_preprocessing import DataPreprocessor

def test_model_architecture():
    """Test if model can be built successfully"""
    print("Testing model architecture...")
    
    try:
        cnn = LungCancerCNN(input_shape=(224, 224, 3))
        
        # Test custom CNN
        print("\n1. Building Custom CNN...")
        model = cnn.build_custom_cnn()
        model = cnn.compile_model(model)
        print("✓ Custom CNN built successfully")
        print(f"   Total parameters: {model.count_params():,}")
        
        # Test transfer learning model
        print("\n2. Building Transfer Learning Model...")
        model_tl = cnn.build_transfer_learning_model(base_model='resnet50')
        model_tl = cnn.compile_model(model_tl)
        print("✓ Transfer Learning model built successfully")
        print(f"   Total parameters: {model_tl.count_params():,}")
        
        return True
    except Exception as e:
        print(f"❌ Error building model: {str(e)}")
        return False

def test_data_preprocessing():
    """Test data preprocessing functionality"""
    print("\nTesting data preprocessing...")
    
    try:
        preprocessor = DataPreprocessor('data/lung_colon_image_set/lung_image_sets')
        
        # Test data augmentation
        print("\n3. Testing Data Augmentation...")
        datagen = preprocessor.get_data_augmentation()
        print("✓ Data augmentation configured successfully")
        
        return True
    except Exception as e:
        print(f"❌ Error in preprocessing: {str(e)}")
        return False

def test_prediction_pipeline():
    """Test prediction with dummy data"""
    print("\nTesting prediction pipeline...")
    
    try:
        print("\n4. Testing Prediction with Dummy Data...")
        cnn = LungCancerCNN(input_shape=(224, 224, 3))
        model = cnn.build_custom_cnn()
        model = cnn.compile_model(model)
        
        # Create dummy image
        dummy_image = np.random.rand(1, 224, 224, 3).astype('float32')
        
        # Make prediction
        cancer_pred, stage_pred = model.predict(dummy_image, verbose=0)
        
        print("✓ Prediction pipeline working")
        print(f"   Cancer prediction shape: {cancer_pred.shape}")
        print(f"   Stage prediction shape: {stage_pred.shape}")
        
        return True
    except Exception as e:
        print(f"❌ Error in prediction: {str(e)}")
        return False

def main():
    print("="*60)
    print("LUNG CANCER DETECTION - MODEL TEST")
    print("="*60)
    
    results = []
    
    # Run tests
    results.append(test_model_architecture())
    results.append(test_data_preprocessing())
    results.append(test_prediction_pipeline())
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    if all(results):
        print("\n✓ All tests passed! System is ready for training.")
    else:
        print("\n❌ Some tests failed. Please check the errors above.")
    
    print("\nNext steps:")
    print("1. Download dataset from Kaggle")
    print("2. Run: python quick_start.py")
    print("   OR")
    print("   Run: python main.py --mode train")
    print("="*60)

if __name__ == '__main__':
    main()
