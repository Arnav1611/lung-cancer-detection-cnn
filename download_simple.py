"""
Simple dataset downloader using kagglehub
Run this script to quickly download the dataset
"""

import kagglehub

# Download latest version
path = kagglehub.dataset_download("andrewmvd/lung-and-colon-cancer-histopathological-images")

print("Path to dataset files:", path)
print("\n" + "="*60)
print("Dataset downloaded successfully!")
print("="*60)
print(f"\nDataset location: {path}")
print("\nTo use this dataset, update the data_dir in config.py to:")
print(f"  '{path}/lung_colon_image_set/lung_image_sets'")
print("\nOr run the training with custom data directory:")
print(f"  python main.py --mode train --data_dir \"{path}/lung_colon_image_set/lung_image_sets\"")
print("\n" + "="*60)
