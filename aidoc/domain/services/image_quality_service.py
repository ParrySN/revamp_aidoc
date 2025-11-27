# aidoc/domain/services/image_quality_service.py
from io import BytesIO
from PIL import Image
import tensorflow as tf
import numpy as np
import os

# Lazy load the model to avoid startup errors
_interpreter = None
_input_details = None
_output_details = None

def get_model():
    global _interpreter, _input_details, _output_details
    if _interpreter is None:
        # Model path: aidoc/domain/models/imageQualityChecker.tflite
        model_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "models",
            "imageQualityChecker.tflite"
        )
        _interpreter = tf.lite.Interpreter(model_path=model_path)
        _interpreter.allocate_tensors()
        _input_details = _interpreter.get_input_details()
        _output_details = _interpreter.get_output_details()
    return _interpreter, _input_details, _output_details

class ImageQualityService:
    # Available quality classes (from Tutorial.ipynb)
    CLASSES = [
        'Mis Orientation',
        'Non Standard',
        'Others',
        'Standard'
    ]
    
    @staticmethod
    def predict_image(image, imgsz=256):
        """
        Predicts image quality using TFLite model (following Tutorial.ipynb)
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
        class_name = ImageQualityService.CLASSES[class_id]
        confidence = output_data[0][class_id]
        
        return {
            'Class_ID': class_id,
            'Class_Name': class_name,
            'Confidence': confidence
        }
    
    @staticmethod
    def check_quality_from_file(image_file):
        """
        Receives a FileStorage object and returns image quality prediction.
        """
        try:
            # Read file and convert to PIL Image
            image_bytes = image_file.read()
            image = Image.open(BytesIO(image_bytes))
            
            # Convert RGBA to RGB if needed
            if image.mode in ('RGBA', 'LA') or (image.mode == 'P' and 'transparency' in image.info):
                image.load()
                alpha = Image.new("RGB", image.size, (255, 255, 255))
                alpha.paste(image, mask=image.split()[3] if len(image.split()) > 3 else None)
                image = alpha
            elif image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Run prediction
            result = ImageQualityService.predict_image(image, imgsz=256)
            
            # Return formatted response
            return {
                "success": True,
                "class_id": int(result['Class_ID']),
                "class_name": result['Class_Name'],
                "confident": float(result['Confidence'])
            }

        except FileNotFoundError as e:
            return {
                "success": False,
                "error": f"Model file not found: {str(e)}"
            }
        except Exception as e:
            print(f"Error processing image: {e}")
            return {
                "success": False,
                "error": f"Failed to process image: {str(e)}"
            }
    
    @staticmethod
    def check_quality_from_base64(image_base64):
        """
        Receives base64 encoded image and returns quality prediction.
        """
        import base64
        
        try:
            # Decode base64 and convert to PIL Image
            image_bytes = base64.b64decode(image_base64)
            image = Image.open(BytesIO(image_bytes))
            
            # Convert RGBA to RGB if needed
            if image.mode in ('RGBA', 'LA') or (image.mode == 'P' and 'transparency' in image.info):
                image.load()
                alpha = Image.new("RGB", image.size, (255, 255, 255))
                alpha.paste(image, mask=image.split()[3] if len(image.split()) > 3 else None)
                image = alpha
            elif image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Run prediction
            result = ImageQualityService.predict_image(image, imgsz=256)
            
            # Return formatted response
            return {
                "success": True,
                "class_id": int(result['Class_ID']),
                "class_name": result['Class_Name'],
                "confident": float(result['Confidence'])
            }

        except FileNotFoundError as e:
            return {
                "success": False,
                "error": f"Model file not found: {str(e)}"
            }
        except Exception as e:
            print(f"Error processing base64 image: {e}")
            return {
                "success": False,
                "error": f"Failed to process image: {str(e)}"
            }