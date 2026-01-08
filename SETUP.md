# 🚀 Setup Guide for Krishi Sahayak

## Prerequisites

- Python 3.8 or higher
- Git
- 8GB+ RAM recommended
- GPU support (optional but recommended for training)

## Installation Steps

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/krishi-sahayak.git
cd krishi-sahayak
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Download Datasets

Due to size limitations, datasets are not included in the repository. Download them from:

#### Crop Health Dataset
- **Source**: Longitudinal Nutrient Deficiency Dataset
- **Location**: `data/longitudinal_nutrient_deficiency/`
- **Format**: Images organized by field directories

#### Pest Detection Dataset
- **Source**: OPA Pest Detection Dataset
- **Location**: `data/OPA_Pest_DIP_AI/`
- **Format**: YOLO format with annotations

#### Weed Detection Dataset
- **Source**: Weed Detection Dataset
- **Location**: `data/weed_detection_dataset/`
- **Format**: Images with segmentation masks

#### Irrigation Dataset
- **Source**: Agriculture Vision 2021
- **Location**: `data/Agriculture-Vision-2021/`
- **Format**: Multispectral images (NIR + RGB)

### 5. Configure API Keys

1. Get a Groq API key from [Groq Console](https://console.groq.com/)
2. Update `config.py` with your API key:
```python
GROQ_API_KEY = "your_groq_api_key_here"
```

### 6. Train Models (Optional)

If you want to train models from scratch:

```bash
# Train crop health model
python train_crop_health_model.py

# Train pest detection model
python train_pest_detection_model.py

# Train weed segmentation model
python train_weed_segmentation_model.py

# Train multi-task model
python train_multi_task_model.py
```

### 7. Run the Application

```bash
streamlit run app.py
```

The application will be available at `http://localhost:8501`

## Troubleshooting

### Common Issues

1. **Import Errors**: Ensure all dependencies are installed
2. **Model Not Found**: Run training scripts or download pre-trained models
3. **API Key Issues**: Verify your Groq API key is valid
4. **Memory Issues**: Reduce batch size in training scripts

### Performance Tips

1. **GPU Acceleration**: Install CUDA for faster training
2. **Memory Management**: Close other applications during training
3. **Dataset Size**: Start with smaller datasets for testing

## Project Structure

```
krishi-sahayak/
├── app.py                 # Main Streamlit application
├── config.py             # Configuration settings
├── requirements.txt      # Python dependencies
├── pages/               # Streamlit pages
├── modules/             # Core modules
├── models/              # Model files
├── data/                # Datasets (not included)
└── train_*.py          # Training scripts
```

## Support

For issues and questions:
- Create an issue on GitHub
- Check the documentation in README.md
- Review the troubleshooting section above

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

---

**Happy Farming with AI! 🌾**