# 🌾 Krishi Sahayak - AI-Powered Agriculture Assistant

**Empowering Indian farmers with cutting-edge AI technology for crop health monitoring, pest detection, weed management, and irrigation optimization.**

## 🚀 Project Overview

Krishi Sahayak is a comprehensive Digital Image Processing and AI project designed specifically for Indian agriculture. It provides farmers with intelligent tools to monitor crop health, detect pests, manage weeds, and optimize irrigation through advanced computer vision and machine learning technologies.

### 🎯 Key Features

- **🌿 Crop Health & Monitoring**: Advanced AI-powered analysis with confidence charts and detailed nutrient deficiency reports
- **🐛 Pest Detection**: Real-time pest identification with bounding box visualization and integrated pest management strategies
- **🌱 Weed Detection**: Pixel-level weed segmentation for precision farming and targeted herbicide application
- **💧 Irrigation Management**: NDVI-based water stress analysis with heatmaps and smart irrigation recommendations
- **⭐ Multi-head CNN Architecture**: Comprehensive single-model analysis covering all agricultural aspects without pretrained models
- **🤖 AI Chatbot Assistant**: Intelligent chatbot providing expert agricultural advice without requiring API keys
- **📊 Performance Analytics**: Detailed model performance metrics with statistical analysis and visualization

## 🛠️ Technology Stack

- **Frontend**: Streamlit with custom CSS styling
- **AI/ML**: TensorFlow, PyTorch, YOLOv8, U-Net
- **Computer Vision**: OpenCV, PIL
- **Data Visualization**: Plotly, Matplotlib, Seaborn
- **Chatbot**: Groq API (for specialized chatbots) + Foundational AI (for general assistant)
- **Data Processing**: NumPy, Pandas, Scikit-learn

## 📁 Project Structure

```
Krishi Sahayak/
├── app.py                          # Main Streamlit application
├── config.py                       # Configuration and settings
├── requirements.txt                 # Python dependencies
├── README.md                       # Project documentation
├── pages/                          # Streamlit pages
│   ├── 1_🌿_Crop_Health.py         # Crop health analysis
│   ├── 2_🐛_Pest_Detection.py      # Pest detection
│   ├── 3_🌱_Weed_Detection.py      # Weed detection
│   ├── 4_💧_Irrigation.py          # Irrigation management
│   ├── 5_⭐_Unified_Analysis.py    # Multi-head CNN analysis
│   ├── 6_🤖_AI_Chatbot.py          # Foundational chatbot
│   └── 7_📊_Performance_Analytics.py # Performance analysis
├── modules/                        # Core modules
│   ├── __init__.py
│   ├── preprocessing.py            # Image preprocessing
│   ├── model_inference.py         # Model inference
│   ├── chatbot.py                 # Chatbot functionality
│   ├── data_loader.py             # Data loading utilities
│   └── visualization.py           # Visualization tools
├── models/                         # Model files
│   ├── fine-tuned/                 # Trained models
│   └── logs/                      # Training logs
├── data/                          # Datasets
│   ├── Agriculture-Vision-2021/   # Irrigation dataset
│   ├── longitudinal_nutrient_deficiency/ # Crop health dataset
│   ├── OPA_Pest_DIP_AI/           # Pest detection dataset
│   └── weed_detection_dataset/    # Weed detection dataset
└── train_*.py                     # Training scripts
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Krishi-Sahayak
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Access the application**
   - Open your browser and navigate to `http://localhost:8501`
   - The application will load with the main Krishi Sahayak interface

## 📊 Datasets Used

### 1. Crop Health & Nutrient Deficiency
- **Dataset**: Longitudinal Nutrient Deficiency Dataset
- **Classes**: Healthy, Nitrogen Deficiency, Potassium Deficiency, General Stress
- **Task**: Classification
- **Model**: ResNet-based CNN

### 2. Pest Detection
- **Dataset**: OPA Pest Detection Dataset
- **Classes**: 18+ pest types including Atlas-moth, Grasshopper, Stem-borer, etc.
- **Task**: Object Detection
- **Model**: YOLOv8

### 3. Weed Detection
- **Dataset**: Weed Detection Dataset
- **Classes**: Weed, Background
- **Task**: Segmentation
- **Model**: U-Net

### 4. Irrigation Management
- **Dataset**: Agriculture Vision 2021
- **Task**: NDVI Analysis
- **Model**: Custom NDVI processing

## 🎯 Usage Guide

### Crop Health Analysis
1. Navigate to the Crop Health page
2. Upload a close-up image of crop leaves
3. Click "Analyze Crop Health"
4. View detailed analysis with confidence charts
5. Download comprehensive report

### Pest Detection
1. Go to the Pest Detection page
2. Upload a crop image
3. Click "Detect Pests"
4. View detected pests with bounding boxes
5. Get specific pest management advice

### Weed Detection
1. Access the Weed Detection page
2. Upload a field image
3. Click "Detect Weeds"
4. View weed segmentation masks
5. Get targeted herbicide recommendations

### Irrigation Management
1. Visit the Irrigation Management page
2. Upload multispectral images (NIR + Red bands)
3. Click "Analyze Irrigation Stress"
4. View NDVI heatmaps and water stress zones
5. Get smart irrigation recommendations

### Multi-head CNN Analysis
1. Go to the Unified Analysis page
2. Upload any agricultural image
3. Click "Run Unified Analysis"
4. Get comprehensive analysis across all sectors

### AI Chatbot Assistant
1. Navigate to the AI Chatbot page
2. Ask any agriculture-related questions
3. Get expert advice without API keys
4. Access specialized chatbots for each sector

## 📈 Model Performance

| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| Crop Health | 94.0% | 92.0% | 91.0% | 91.5% |
| Pest Detection | 87.0% | 89.0% | 85.0% | 87.0% |
| Weed Detection | 82.0% | 85.0% | 88.0% | 86.5% |
| Irrigation | 91.0% | 88.0% | 89.0% | 88.5% |
| Unified Model | 83.5% | 85.0% | 82.0% | 83.5% |

## 🔧 Configuration

### API Keys
- **Groq API**: Used for specialized chatbots (configured in `config.py`)
- **No API keys required** for the foundational chatbot

### Model Paths
- All models use relative paths for portability
- Models are stored in `models/fine-tuned/`
- Datasets are in `data/` directory

### Customization
- Modify `config.py` for different datasets or model configurations
- Update CSS styling in `CUSTOM_CSS` variable
- Add new pest advisories in `PEST_ADVISORIES`

## 📊 Report Generation

Each analysis generates comprehensive reports including:

1. **Executive Summary**: Key findings and recommendations
2. **Risk Assessment**: Severity levels and urgency
3. **Timeline Recommendations**: Immediate, short-term, and long-term actions
4. **Cost-Benefit Analysis**: Treatment costs vs. potential losses
5. **Action Checklist**: Step-by-step actionable items
6. **Follow-up Actions**: Monitoring and reassessment plans
7. **Prevention Strategies**: Long-term preventive measures

## 🤝 Contributing

We welcome contributions to improve Krishi Sahayak! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Indian Agriculture Community**: For inspiration and real-world challenges
- **Open Source Community**: For the amazing tools and libraries
- **Dataset Providers**: For providing high-quality agricultural datasets
- **Farmers**: The ultimate beneficiaries and testers of this technology

## 📞 Support

For support, questions, or feedback:

- **Email**: [Your Email]
- **GitHub Issues**: [Repository Issues Page]
- **Documentation**: [Project Wiki]

## 🌟 Future Enhancements

- [ ] Mobile app development
- [ ] Real-time drone integration
- [ ] Weather data integration
- [ ] Market price analysis
- [ ] Multi-language support
- [ ] Offline mode capability

---

**Built with ❤️ for Indian Farmers | Jai Jawan, Jai Kisan!**

*Krishi Sahayak - Empowering Indian Agriculture with AI Technology*
