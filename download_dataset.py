"""
Dataset Download Helper Script
This script helps download the dataset from Kaggle using kagglehub
"""

import os
import sys
import shutil

def check_kagglehub_setup():
    """Check if kagglehub is installed"""
    try:
        import kagglehub
        print("✓ kagglehub package installed")
        return True
    except ImportError:
        print("❌ kagglehub package not installed")
        print("\nInstall it using:")
        print("pip install kagglehub")
        return False

def download_dataset():
    """Download the dataset from Kaggle using kagglehub"""
    dataset_name = "andrewmvd/lung-and-colon-cancer-histopathological-images"
    
    print(f"\nDownloading dataset: {dataset_name}")
    print("This may take several minutes...")
    print("\nNote: kagglehub will cache the dataset in ~/.cache/kagglehub/")
    
    try:
        import kagglehub
        
        # Download latest version
        path = kagglehub.dataset_download(dataset_name)
        
        print(f"\n✓ Dataset downloaded successfully!")
        print(f"Path to dataset files: {path}")
        
        # Create symlink or copy to data directory
        data_dir = "data"
        os.makedirs(data_dir, exist_ok=True)
        
        # Check if dataset has the expected structure
        lung_colon_path = os.path.join(path, "lung_colon_image_set")
        if os.path.exists(lung_colon_path):
            target_path = os.path.join(data_dir, "lung_colon_image_set")
            
            # Create symlink (or copy if symlink fails)
            if not os.path.exists(target_path):
                try:
                    # Try creating symlink (works on Windows 10+ with developer mode)
                    os.symlink(lung_colon_path, target_path, target_is_directory=True)
                    print(f"✓ Created symlink: {target_path} -> {lung_colon_path}")
                except (OSError, NotImplementedError):
                    # If symlink fails, inform user
                    print(f"\n⚠ Could not create symlink. Dataset is at: {path}")
                    print(f"\nTo use the dataset, either:")
                    print(f"1. Update data_dir in config.py to: {path}")
                    print(f"2. Or manually copy/move the folder to: {target_path}")
            else:
                print(f"✓ Dataset already linked at: {target_path}")
        else:
            # Dataset might be directly in path
            print(f"\n⚠ Dataset structure different than expected")
            print(f"Dataset location: {path}")
            print(f"\nPlease check the structure and update data_dir in config.py if needed")
        
        # Verify structure and count images
        expected_path = os.path.join(path, "lung_colon_image_set", "lung_image_sets")
        if not os.path.exists(expected_path):
            # Try alternate path
            expected_path = os.path.join(path, "lung_image_sets")
        
        if os.path.exists(expected_path):
            print("\n✓ Dataset structure verified")
            print(f"Images location: {expected_path}")
            
            # Count images
            for subdir in ['lung_aca', 'lung_scc', 'lung_n']:
                subdir_path = os.path.join(expected_path, subdir)
                if os.path.exists(subdir_path):
                    count = len([f for f in os.listdir(subdir_path) if f.endswith(('.jpeg', '.jpg', '.png'))])
                    print(f"  - {subdir}: {count} images")
            
            # Update config suggestion
            print(f"\n✓ Ready to use!")
            print(f"If needed, update config.py data_dir to: {expected_path}")
        else:
            print(f"\n⚠ Please verify the dataset structure at: {path}")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Error downloading dataset: {str(e)}")
        return False

def manual_download_instructions():
    """Provide manual download instructions"""
    print("\n" + "="*60)
    print("MANUAL DOWNLOAD INSTRUCTIONS")
    print("="*60)
    print("\n1. Go to:")
    print("   https://www.kaggle.com/datasets/andrewmvd/lung-and-colon-cancer-histopathological-images")
    print("\n2. Click 'Download' button (requires Kaggle account)")
    print("\n3. Extract the downloaded ZIP file")
    print("\n4. Move the extracted folder to:")
    print(f"   {os.path.abspath('data')}")
    print("\n5. Final structure should be:")
    print("   data/")
    print("   └── lung_colon_image_set/")
    print("       └── lung_image_sets/")
    print("           ├── lung_aca/")
    print("           ├── lung_scc/")
    print("           └── lung_n/")
    print("\n" + "="*60)

def main():
    print("="*60)
    print("LUNG CANCER DATASET DOWNLOADER")
    print("Using kagglehub for easy download")
    print("="*60)
    
    # Check kagglehub setup
    if not check_kagglehub_setup():
        print("\nPlease install kagglehub first:")
        print("pip install kagglehub")
        manual_download_instructions()
        return
    
    # Ask user confirmation
    print("\n" + "-"*60)
    print("This will download the dataset using kagglehub.")
    print("The dataset will be cached in ~/.cache/kagglehub/")
    response = input("\nDownload dataset now? (y/n): ").strip().lower()
    
    if response == 'y':
        success = download_dataset()
        
        if success:
            print("\n" + "="*60)
            print("✓ SETUP COMPLETE!")
            print("="*60)
            print("\nNext steps:")
            print("1. Run: python test_model.py")
            print("2. Run: python quick_start.py")
            print("   OR")
            print("   Run: python main.py --mode train")
        else:
            manual_download_instructions()
    else:
        print("\nDownload cancelled.")
        manual_download_instructions()

if __name__ == '__main__':
    main()
