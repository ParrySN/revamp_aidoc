# model.py
import tensorflow as tf
import numpy as np
from PIL import Image
import os

# Lazy load the model to avoid startup errors
_interpreter = None
_input_details = None
_output_details = None

def get_model():
    """Load and cache the TFLite model"""
    global _interpreter, _input_details, _output_details
    if _interpreter is None:
        model_path = os.path.join(os.path.dirname(__file__), "imageQualityChecker.tflite")
        _interpreter = tf.lite.Interpreter(model_path=model_path)
        _interpreter.allocate_tensors()
        _input_details = _interpreter.get_input_details()
        _output_details = _interpreter.get_output_details()
    return _interpreter, _input_details, _output_details

class ImageQualityModel:
    """TensorFlow Lite model wrapper for image quality prediction"""
    
    # Available quality classes
    CLASSES = [
        'Mis Orientation',
        'Non Standard',
        'Others',
        'Standard'
    ]
    
    @staticmethod
    def predict(image: Image.Image, imgsz: int = 256) -> dict:
        """
        Predict image quality using TFLite model
        
        Args:
            image: PIL Image object (should be RGB)
            imgsz: Input size for the model (default: 256)
            
        Returns:
            dict: Prediction results with class_id, class_name, and confidence
        """
        # Get model components
        interpreter, input_details, output_details = get_model()
        
        # Preprocess the image
        resized_image = image.resize((imgsz, imgsz))
        input_data = np.array(resized_image).astype(np.float32) / 255.0
        input_data = np.expand_dims(input_data, axis=0)
        
        # Run inference
        interpreter.set_tensor(input_details[0]['index'], input_data)
        interpreter.invoke()
        output_data = interpreter.get_tensor(output_details[0]['index'])
        
        # Get prediction
        class_id = np.argmax(output_data[0])
        class_name = ImageQualityModel.CLASSES[class_id]
        confidence = output_data[0][class_id]
        
        return {
            'class_id': int(class_id),
            'class_name': class_name,
            'confidence': float(confidence)
        }
