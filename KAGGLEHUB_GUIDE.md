# Using kagglehub for Dataset Download

## What is kagglehub?

`kagglehub` is the official, simplified Python library for downloading Kaggle datasets. It's easier to use than the older `kaggle` API because:

- ✅ No API token configuration needed (uses browser authentication)
- ✅ Automatic caching (downloads once, reuses cached data)
- ✅ Simpler API (just one function call)
- ✅ Automatic version management

## Installation

```bash
pip install kagglehub
```

This is already included in `requirements.txt`.

## Quick Download

### Method 1: Simple Script (Recommended)

```bash
python download_simple.py
```

This runs:
```python
import kagglehub

path = kagglehub.dataset_download("andrewmvd/lung-and-colon-cancer-histopathological-images")
print("Path to dataset files:", path)
```

**Output:**
```
Path to dataset files: C:\Users\YourName\.cache\kagglehub\datasets\andrewmvd\lung-and-colon-cancer-histopathological-images\versions\2
```

### Method 2: Helper Script (With Verification)

```bash
python download_dataset.py
```

This script:
- Downloads the dataset using kagglehub
- Verifies the structure
- Counts images in each category
- Attempts to create a symlink to `data/` folder
- Provides instructions if symlink fails

## Using the Downloaded Dataset

### Option 1: Update config.py

After downloading, update the `data_dir` in `config.py`:

```python
DATA_CONFIG = {
    'data_dir': 'C:/Users/YourName/.cache/kagglehub/datasets/andrewmvd/lung-and-colon-cancer-histopathological-images/versions/2/lung_colon_image_set/lung_image_sets',
    # ... rest of config
}
```

### Option 2: Use Command Line Argument

```bash
python main.py --mode train --data_dir "C:/Users/YourName/.cache/kagglehub/.../lung_image_sets"
```

### Option 3: Create Symlink (Windows 10+)

If you have Windows 10+ with Developer Mode enabled:

```bash
# Windows (PowerShell as Admin)
New-Item -ItemType SymbolicLink -Path "data\lung_colon_image_set" -Target "C:\Users\YourName\.cache\kagglehub\...\lung_colon_image_set"

# Linux/Mac
ln -s ~/.cache/kagglehub/.../lung_colon_image_set data/lung_colon_image_set
```

### Option 4: Copy the Dataset

```bash
# Windows
xcopy /E /I "C:\Users\YourName\.cache\kagglehub\...\lung_colon_image_set" "data\lung_colon_image_set"

# Linux/Mac
cp -r ~/.cache/kagglehub/.../lung_colon_image_set data/
```

## Authentication

### First Time Use

When you first run kagglehub, it may:

1. **Open your browser** for Kaggle authentication
2. **Ask for permission** to access your Kaggle account
3. **Cache credentials** for future use

This is normal and only happens once!

### Manual Authentication (if needed)

If automatic authentication fails:

```python
import kagglehub

# This will prompt for authentication
kagglehub.login()
```

## Advantages of kagglehub

### vs. Manual Download
- ✅ Automated and scriptable
- ✅ Version control
- ✅ Automatic caching

### vs. Old kaggle API
- ✅ No API token file needed
- ✅ Simpler authentication
- ✅ Better caching
- ✅ Cleaner API

## Troubleshooting

### Issue: "kagglehub not found"
**Solution:**
```bash
pip install kagglehub
```

### Issue: Authentication fails
**Solution:**
1. Make sure you're logged into Kaggle in your browser
2. Try running the script again
3. If still fails, try manual authentication:
```python
import kagglehub
kagglehub.login()
```

### Issue: Dataset path too long (Windows)
**Solution:**
Use the `--data_dir` argument with a shorter path or enable long paths in Windows:
```bash
# Run as Administrator
New-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\FileSystem" -Name "LongPathsEnabled" -Value 1 -PropertyType DWORD -Force
```

### Issue: Slow download
**Solution:**
- This is normal for large datasets (~5GB)
- Download happens only once, then cached
- Subsequent runs use cached data instantly

## Cache Location

kagglehub caches datasets at:

- **Windows**: `C:\Users\<username>\.cache\kagglehub\`
- **Linux**: `~/.cache/kagglehub/`
- **Mac**: `~/.cache/kagglehub/`

You can clear the cache to free space:
```bash
# Windows
rmdir /s /q "%USERPROFILE%\.cache\kagglehub"

# Linux/Mac
rm -rf ~/.cache/kagglehub
```

## Example: Complete Workflow

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Download dataset (first time only)
python download_simple.py

# Output shows path, e.g.:
# Path to dataset files: C:\Users\...\kagglehub\...\versions\2

# 3. Train with the path
python main.py --mode train --data_dir "C:\Users\...\versions\2\lung_colon_image_set\lung_image_sets"

# 4. Or update config.py and just run:
python main.py --mode train
```

## Comparison: Old vs New Method

### Old Method (kaggle API)
```python
import kaggle

# Requires kaggle.json in ~/.kaggle/
kaggle.api.dataset_download_files(
    "andrewmvd/lung-and-colon-cancer-histopathological-images",
    path="data",
    unzip=True
)
```

### New Method (kagglehub)
```python
import kagglehub

# No configuration needed!
path = kagglehub.dataset_download(
    "andrewmvd/lung-and-colon-cancer-histopathological-images"
)
```

**Much simpler!** ✨

## Additional Resources

- [kagglehub Documentation](https://github.com/Kaggle/kagglehub)
- [Kaggle Datasets](https://www.kaggle.com/datasets)
- [Dataset Page](https://www.kaggle.com/datasets/andrewmvd/lung-and-colon-cancer-histopathological-images)

---

**Recommendation**: Use `python download_simple.py` for the easiest experience!
