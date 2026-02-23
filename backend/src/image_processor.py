"""
Image processing and feature extraction for signatures
Fallback mode without heavy dependencies
"""
import hashlib
import base64
from io import BytesIO
import numpy as np

try:
    import cv2
    CV2_AVAILABLE = True
except ImportError:
    CV2_AVAILABLE = False

try:
    from PIL import Image
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False


class ImageProcessor:
    """Process and extract features from signature images"""
    
    def __init__(self):
        self.target_size = (256, 128)
        
    def base64_to_image(self, base64_string):
        """Convert base64 string to PIL Image"""
        try:
            if PIL_AVAILABLE:
                # Remove data URI prefix if present
                if ',' in base64_string:
                    base64_string = base64_string.split(',')[1]
                
                image_data = base64.b64decode(base64_string)
                image = Image.open(BytesIO(image_data))
                return image
        except Exception as e:
            print(f"Error converting base64 to image: {e}")
        return None
    
    def image_to_cv2(self, image):
        """Convert PIL Image to OpenCV format"""
        if CV2_AVAILABLE and PIL_AVAILABLE:
            return cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
        return None
    
    def create_hash(self, image_data):
        """Create SHA256 hash of image data"""
        try:
            if isinstance(image_data, str):
                image_bytes = image_data.encode('utf-8') if not isinstance(image_data, bytes) else image_data
            else:
                image_bytes = str(image_data).encode('utf-8')
            
            hash_object = hashlib.sha256(image_bytes)
            return hash_object.hexdigest()
        except Exception as e:
            print(f"Error creating hash: {e}")
            return ""
    
    def extract_features(self, signature_image):
        """
        Extract deterministic features from signature image
        Returns consistent features for same image
        """
        try:
            features = {}
            
            # 1. Image hash for exact match detection
            if isinstance(signature_image, str):
                features['image_hash'] = self.create_hash(signature_image)
            
            # 2. Extract pixel statistics from base64 image
            pixel_stats = self._extract_pixel_statistics(signature_image)
            features['pixel_stats'] = pixel_stats
            
            # 3. Create feature vector from statistics
            feature_vector = self._create_feature_vector(pixel_stats)
            features['feature_vector'] = feature_vector
            
            return features
        
        except Exception as e:
            print(f"Error extracting features: {e}")
            return {'image_hash': '', 'pixel_stats': {}, 'feature_vector': []}
    
    def _extract_pixel_statistics(self, signature_image):
        """Extract pixel-based statistics from image"""
        try:
            # Convert base64 to image array
            image_array = self._base64_to_array(signature_image)
            if image_array is None:
                return {}
            
            # Convert to grayscale if needed
            if len(image_array.shape) == 3:
                image_array = np.mean(image_array, axis=2)
            
            # Normalize to 0-1
            image_array = image_array / 255.0 if image_array.max() > 1 else image_array
            
            # Calculate statistics
            stats = {
                'mean': float(np.mean(image_array)),
                'std': float(np.std(image_array)),
                'min': float(np.min(image_array)),
                'max': float(np.max(image_array)),
                'median': float(np.median(image_array)),
                'histogram': np.histogram(image_array, bins=32)[0].tolist(),
                'shape': image_array.shape
            }
            
            return stats
        except Exception as e:
            print(f"Error extracting pixel statistics: {e}")
            return {}
    
    def _base64_to_array(self, base64_string):
        """Convert base64 string to numpy array"""
        try:
            if ',' in base64_string:
                base64_string = base64_string.split(',')[1]
            
            image_data = base64.b64decode(base64_string)
            
            if PIL_AVAILABLE:
                image = Image.open(BytesIO(image_data))
                return np.array(image)
            else:
                # Fallback: create basic array from bytes
                return np.frombuffer(image_data, dtype=np.uint8).reshape(-1, 1)
        except Exception as e:
            print(f"Error converting base64 to array: {e}")
            return None
    
    def _create_feature_vector(self, pixel_stats):
        """Create feature vector from pixel statistics"""
        if not pixel_stats:
            return [0] * 40
        
        try:
            vector = [
                pixel_stats.get('mean', 0),
                pixel_stats.get('std', 0),
                pixel_stats.get('min', 0),
                pixel_stats.get('max', 0),
                pixel_stats.get('median', 0),
            ]
            
            # Add histogram bins (32 values)
            histogram = pixel_stats.get('histogram', [0] * 32)
            if isinstance(histogram, list):
                vector.extend(histogram[:32])  # Take first 32
            
            # Pad to 40 dimensions
            while len(vector) < 40:
                vector.append(0)
            
            return vector[:40]
        except Exception as e:
            print(f"Error creating feature vector: {e}")
            return [0] * 40
    
    def preprocess_for_model(self, signature_image):
        """Preprocess image for ML model"""
        try:
            image = self._base64_to_array(signature_image)
            if image is None:
                return np.random.rand(256, 128, 1).astype(np.float32)
            
            # Ensure correct shape
            if len(image.shape) == 2:
                image = np.expand_dims(image, axis=-1)
            
            return image.astype(np.float32)
        except Exception as e:
            print(f"Error preprocessing image: {e}")
            return None

