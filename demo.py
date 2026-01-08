#!/usr/bin/env python3
"""
Demo script for Krishi Sahayak - AI-Powered Agriculture Assistant
This script demonstrates the core functionality without requiring datasets or trained models.
"""

import numpy as np
import cv2
from modules import preprocessing, model_inference
import matplotlib.pyplot as plt

def demo_crop_health():
    """Demo crop health analysis"""
    print("🌿 Crop Health Analysis Demo")
    print("-" * 40)
    
    # Create a dummy crop image
    dummy_image = np.random.randint(0, 255, (224, 224, 3), dtype=np.uint8)
    
    # Preprocess the image
    processed_image = preprocessing.preprocess_image(dummy_image, 'classification')
    print(f"✅ Image preprocessed to shape: {processed_image.shape}")
    
    # Run inference
    result = model_inference.run_inference(processed_image, "crop_health")
    print(f"✅ Prediction: {result['prediction']}")
    print(f"✅ Confidence: {result['confidence']:.2f}")
    print()

def demo_pest_detection():
    """Demo pest detection"""
    print("🐛 Pest Detection Demo")
    print("-" * 40)
    
    # Create a dummy field image
    dummy_image = np.random.randint(0, 255, (640, 640, 3), dtype=np.uint8)
    
    # Preprocess the image
    processed_image = preprocessing.preprocess_image(dummy_image, 'object_detection')
    print(f"✅ Image preprocessed to shape: {processed_image.shape}")
    
    # Run inference
    result = model_inference.run_inference(processed_image, "pest_detection")
    print(f"✅ Detected {len(result['detections'])} pests")
    
    for i, detection in enumerate(result['detections']):
        print(f"   Pest {i+1}: {detection['label']} (Confidence: {detection['confidence']:.2f})")
    print()

def demo_weed_detection():
    """Demo weed detection"""
    print("🌱 Weed Detection Demo")
    print("-" * 40)
    
    # Create a dummy field image
    dummy_image = np.random.randint(0, 255, (512, 512, 3), dtype=np.uint8)
    
    # Preprocess the image
    processed_image = preprocessing.preprocess_image(dummy_image, 'segmentation')
    print(f"✅ Image preprocessed to shape: {processed_image.shape}")
    
    # Run inference
    result = model_inference.run_inference(processed_image, "weed_detection")
    mask = result['mask']
    
    weed_pixels = np.sum(mask > 0)
    total_pixels = mask.size
    weed_percentage = (weed_pixels / total_pixels) * 100
    
    print(f"✅ Weed coverage: {weed_percentage:.1f}% of the field")
    print(f"✅ Segmentation mask generated: {mask.shape}")
    print()

def demo_irrigation_analysis():
    """Demo irrigation analysis"""
    print("💧 Irrigation Analysis Demo")
    print("-" * 40)
    
    # Create dummy NIR and Red bands
    nir_band = np.random.randint(100, 255, (256, 256), dtype=np.uint8)
    red_band = np.random.randint(50, 200, (256, 256), dtype=np.uint8)
    
    # Calculate NDVI
    ndvi_map = preprocessing.calculate_ndvi(nir_band, red_band)
    print(f"✅ NDVI calculated with range: {ndvi_map.min():.3f} to {ndvi_map.max():.3f}")
    
    # Classify stress zones
    stress_zones = preprocessing.classify_ndvi_zones(ndvi_map)
    print("✅ Water stress analysis:")
    
    for zone, percentage in stress_zones.items():
        print(f"   {zone}: {percentage:.1f}%")
    
    # Create colorized heatmap
    heatmap = preprocessing.colorize_ndvi(ndvi_map)
    print(f"✅ NDVI heatmap generated: {heatmap.shape}")
    print()

def main():
    """Run all demos"""
    print("🌾 Krishi Sahayak - AI Agriculture Assistant Demo")
    print("=" * 50)
    print("This demo shows the core functionality without requiring")
    print("actual datasets or trained models.\n")
    
    try:
        demo_crop_health()
        demo_pest_detection()
        demo_weed_detection()
        demo_irrigation_analysis()
        
        print("🎉 All demos completed successfully!")
        print("\nTo run the full application:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Configure API key in config.py")
        print("3. Run: streamlit run app.py")
        print("\nFor detailed setup instructions, see SETUP.md")
        
    except Exception as e:
        print(f"❌ Demo failed: {str(e)}")
        print("Please check your Python environment and dependencies.")

if __name__ == "__main__":
    main()