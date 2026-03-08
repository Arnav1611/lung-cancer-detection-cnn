# Changelog

## Version 1.1.0 - kagglehub Integration

### Added
- ✨ **download_simple.py** - Simple 3-line script for quick dataset download
- 📚 **KAGGLEHUB_GUIDE.md** - Complete guide for using kagglehub
- 🔄 Updated to use `kagglehub` instead of `kaggle` API

### Changed
- 📦 **requirements.txt** - Replaced `kaggle` with `kagglehub>=0.2.0`
- 🔧 **download_dataset.py** - Rewritten to use kagglehub with better error handling
- 📖 **README.md** - Updated download instructions
- 📖 **GETTING_STARTED.md** - Simplified download steps
- 📖 **QUICK_REFERENCE.md** - Added kagglehub method
- 📖 **INDEX.md** - Added new documentation links

### Benefits
- ✅ **Easier Setup** - No API token configuration needed
- ✅ **Browser Auth** - Uses Kaggle browser authentication
- ✅ **Auto Caching** - Downloads once, reuses cached data
- ✅ **Simpler Code** - Just 3 lines to download dataset
- ✅ **Better UX** - Clearer instructions and error messages

### Migration Guide

#### Old Method (kaggle API)
```python
import kaggle
kaggle.api.dataset_download_files(
    "andrewmvd/lung-and-colon-cancer-histopathological-images",
    path="data",
    unzip=True
)
```

Required:
- API token file at `~/.kaggle/kaggle.json`
- Manual token generation from Kaggle website

#### New Method (kagglehub)
```python
import kagglehub
path = kagglehub.dataset_download(
    "andrewmvd/lung-and-colon-cancer-histopathological-images"
)
```

Required:
- Just browser authentication (automatic)
- No manual configuration

### Usage

#### Quick Download
```bash
python download_simple.py
```

#### With Verification
```bash
python download_dataset.py
```

#### Update Config
After download, update `config.py`:
```python
DATA_CONFIG = {
    'data_dir': '<path_shown_by_script>/lung_colon_image_set/lung_image_sets',
    # ...
}
```

Or use command line:
```bash
python main.py --mode train --data_dir "<path>/lung_image_sets"
```

---

## Version 1.0.0 - Initial Release

### Features
- 🧠 Custom CNN architecture
- 🔄 Transfer learning with ResNet50
- 📊 Dual-task learning (cancer detection + staging)
- 🎨 Data augmentation
- 📈 Comprehensive evaluation metrics
- 💻 Interactive CLI interface
- 🐳 Docker support
- 📚 Extensive documentation (65+ pages)

### Components
- Complete training pipeline
- Prediction system
- Data preprocessing
- Model architectures
- Evaluation utilities
- Interactive interface
- Jupyter notebooks
- Docker configuration

### Documentation
- README.md
- SETUP_GUIDE.md
- PROJECT_DOCUMENTATION.md
- WORKFLOW.md
- PROJECT_SUMMARY.md
- QUICK_REFERENCE.md
- GETTING_STARTED.md
- INDEX.md

---

**Current Version**: 1.1.0  
**Last Updated**: February 2026
