"""
Quick Start Script for Lung Cancer Detection
This script provides an interactive way to train and test the model
"""

import os
import sys

def print_banner():
    print("\n" + "="*60)
    print("  LUNG CANCER DETECTION AND STAGING SYSTEM")
    print("  Using Deep Learning (CNN)")
    print("="*60 + "\n")

def check_dataset():
    """Check if dataset exists"""
    data_path = 'data/lung_colon_image_set/lung_image_sets'
    if not os.path.exists(data_path):
        print("❌ Dataset not found!")
        print("\nPlease download the dataset from:")
        print("https://www.kaggle.com/datasets/andrewmvd/lung-and-colon-cancer-histopathological-images")
        print(f"\nExtract and place it at: {data_path}")
        return False
    
    # Check subdirectories
    required_dirs = ['lung_aca', 'lung_scc', 'lung_n']
    for dir_name in required_dirs:
        dir_path = os.path.join(data_path, dir_name)
        if not os.path.exists(dir_path):
            print(f"❌ Missing directory: {dir_name}")
            return False
        count = len(os.listdir(dir_path))
        print(f"✓ Found {count} images in {dir_name}")
    
    return True

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = ['tensorflow', 'numpy', 'cv2', 'sklearn', 'matplotlib']
    missing = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing.append(package)
    
    if missing:
        print(f"❌ Missing packages: {', '.join(missing)}")
        print("\nInstall them using:")
        print("pip install -r requirements.txt")
        return False
    
    print("✓ All dependencies installed")
    return True

def main_menu():
    """Display main menu"""
    while True:
        print("\n" + "-"*60)
        print("MAIN MENU")
        print("-"*60)
        print("1. Train Model (Custom CNN)")
        print("2. Train Model (Transfer Learning - ResNet50)")
        print("3. Make Prediction on Single Image")
        print("4. Check System Requirements")
        print("5. Exit")
        print("-"*60)
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == '1':
            train_model(use_transfer_learning=False)
        elif choice == '2':
            train_model(use_transfer_learning=True)
        elif choice == '3':
            make_prediction()
        elif choice == '4':
            check_system()
        elif choice == '5':
            print("\nThank you for using Lung Cancer Detection System!")
            sys.exit(0)
        else:
            print("❌ Invalid choice. Please try again.")

def train_model(use_transfer_learning=False):
    """Train the model"""
    print("\n" + "="*60)
    print("TRAINING MODE")
    print("="*60)
    
    if not check_dataset():
        return
    
    epochs = input("\nEnter number of epochs (default: 50): ").strip()
    epochs = int(epochs) if epochs else 50
    
    batch_size = input("Enter batch size (default: 32): ").strip()
    batch_size = int(batch_size) if batch_size else 32
    
    cmd = f"python main.py --mode train --epochs {epochs} --batch_size {batch_size}"
    if use_transfer_learning:
        cmd += " --use_transfer_learning"
    
    print(f"\nExecuting: {cmd}\n")
    os.system(cmd)

def make_prediction():
    """Make prediction on an image"""
    print("\n" + "="*60)
    print("PREDICTION MODE")
    print("="*60)
    
    model_path = 'models/best_model.h5'
    if not os.path.exists(model_path):
        print(f"\n❌ Model not found at: {model_path}")
        print("Please train the model first (Option 1 or 2)")
        return
    
    image_path = input("\nEnter path to image file: ").strip()
    
    if not os.path.exists(image_path):
        print(f"❌ Image not found: {image_path}")
        return
    
    cmd = f"python main.py --mode predict --image_path {image_path} --model_path {model_path}"
    print(f"\nExecuting: {cmd}\n")
    os.system(cmd)

def check_system():
    """Check system requirements"""
    print("\n" + "="*60)
    print("SYSTEM CHECK")
    print("="*60 + "\n")
    
    print("Checking dependencies...")
    deps_ok = check_dependencies()
    
    print("\nChecking dataset...")
    data_ok = check_dataset()
    
    print("\nChecking models...")
    if os.path.exists('models/best_model.h5'):
        print("✓ Trained model found")
    else:
        print("❌ No trained model found")
    
    print("\n" + "="*60)
    if deps_ok and data_ok:
        print("✓ System ready for training!")
    else:
        print("❌ Please fix the issues above before proceeding")
    print("="*60)

if __name__ == '__main__':
    print_banner()
    
    print("Performing initial system check...\n")
    check_dependencies()
    
    main_menu()
