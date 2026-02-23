"""
Signature comparison and verification using deterministic feature extraction
"""
import numpy as np
import os
from sklearn.preprocessing import StandardScaler

# Try to import TensorFlow components
try:
    import tensorflow as tf
    from tensorflow import keras
    from tensorflow.keras import layers
    TF_AVAILABLE = True
except ImportError:
    TF_AVAILABLE = False


class SignatureModel:
    """Signature verification model using deterministic features"""
    
    def __init__(self, model_path='models/signature_model.h5'):
        self.model_path = model_path
        self.scaler = StandardScaler()
        self.model = None
        self.threshold = 0.70  # Lower threshold for better match detection
        
        if TF_AVAILABLE:
            self.model = self._build_or_load_model()
    
    def _build_or_load_model(self):
        """Build or load pre-trained model"""
        if os.path.exists(self.model_path):
            try:
                return keras.models.load_model(self.model_path)
            except Exception as e:
                print(f"Error loading model: {e}")
        
        return self._build_model()
    
    def _build_model(self):
        """Build CNN model for signature features"""
        if not TF_AVAILABLE:
            return None
            
        model = keras.Sequential([
            layers.Input(shape=(256, 128, 1)),
            layers.Conv2D(32, (3, 3), activation='relu', padding='same'),
            layers.BatchNormalization(),
            layers.MaxPooling2D((2, 2)),
            layers.Conv2D(64, (3, 3), activation='relu', padding='same'),
            layers.BatchNormalization(),
            layers.MaxPooling2D((2, 2)),
            layers.Conv2D(128, (3, 3), activation='relu', padding='same'),
            layers.BatchNormalization(),
            layers.MaxPooling2D((2, 2)),
            layers.GlobalAveragePooling2D(),
            layers.Dense(256, activation='relu'),
            layers.Dropout(0.5),
            layers.Dense(128, activation='relu'),
            layers.Dropout(0.3),
            layers.Dense(64, activation='relu'),
            layers.Dense(32, activation='relu')
        ])
        
        return model
    
    def extract_features(self, image_processor, signature_data):
        """
        Extract deterministic features from signature image
        
        Args:
            image_processor: ImageProcessor instance
            signature_data: base64 string of signature image
        
        Returns:
            feature_dict: Dictionary with hash and feature vector
        """
        try:
            # Use image processor for consistent feature extraction
            features = image_processor.extract_features(signature_data)
            return features
        
        except Exception as e:
            print(f"Error extracting features: {e}")
            return {
                'image_hash': '',
                'pixel_stats': {},
                'feature_vector': [0] * 40
            }
    
    def predict(self, original_features, new_features):
        """
        Compare original and new signatures
        Returns: (is_genuine, confidence_score)
        
        Args:
            original_features: dict with 'image_hash', 'pixel_stats', 'feature_vector'
            new_features: dict with same structure
        
        Returns:
            tuple: (is_genuine bool, confidence float 0-1)
        """
        try:
            # 1. EXACT MATCH: Check image hash
            orig_hash = original_features.get('image_hash', '')
            new_hash = new_features.get('image_hash', '')
            
            if orig_hash and new_hash and orig_hash == new_hash:
                return True, 1.0  # Perfect match
            
            # 2. FEATURE-BASED MATCH: Compare feature vectors
            orig_vector = np.array(original_features.get('feature_vector', [0] * 40))
            new_vector = np.array(new_features.get('feature_vector', [0] * 40))
            
            # Calculate similarity
            similarity = self._cosine_similarity(orig_vector, new_vector)
            
            # 3. STATS-BASED MATCH: Compare pixel statistics
            stats_similarity = self._compare_pixel_stats(
                original_features.get('pixel_stats', {}),
                new_features.get('pixel_stats', {})
            )
            
            # Combine similarities: 60% feature vector, 40% stats
            combined_similarity = (0.6 * similarity) + (0.4 * stats_similarity)
            
            # Determine if genuine
            is_genuine = combined_similarity >= self.threshold
            confidence = max(similarity, combined_similarity)  # Use highest similarity
            
            return is_genuine, confidence
        
        except Exception as e:
            print(f"Error in prediction: {e}")
            return False, 0.0
    
    def _cosine_similarity(self, vec1, vec2):
        """Calculate cosine similarity between two vectors (0 to 1)"""
        try:
            dot_product = np.dot(vec1, vec2)
            norm1 = np.linalg.norm(vec1)
            norm2 = np.linalg.norm(vec2)
            
            if norm1 == 0 or norm2 == 0:
                return 0.5  # Neutral score for empty vectors
            
            similarity = dot_product / (norm1 * norm2)
            # Convert from [-1, 1] to [0, 1]
            return (similarity + 1) / 2
        except:
            return 0.5
    
    def _compare_pixel_stats(self, stats1, stats2):
        """
        Compare pixel statistics between two signature images
        Higher value means more similar
        Returns: similarity score 0-1
        """
        try:
            if not stats1 or not stats2:
                return 0.5
            
            # Compare individual statistics
            similarities = []
            
            # Compare means
            mean_diff = abs(stats1.get('mean', 0) - stats2.get('mean', 0))
            similarities.append(1 - min(mean_diff / 0.5, 1))  # Normalized by 0.5
            
            # Compare standard deviations
            std_diff = abs(stats1.get('std', 0) - stats2.get('std', 0))
            similarities.append(1 - min(std_diff / 0.5, 1))
            
            # Compare histograms using chi-square-like metric
            hist1 = np.array(stats1.get('histogram', [0] * 32))
            hist2 = np.array(stats2.get('histogram', [0] * 32))
            
            if len(hist1) == len(hist2) and hist1.sum() > 0 and hist2.sum() > 0:
                # Normalize histograms
                hist1 = hist1 / hist1.sum()
                hist2 = hist2 / hist2.sum()
                # Use correlation-like similarity
                hist_sim = np.corrcoef(hist1, hist2)[0, 1]
                if np.isnan(hist_sim):
                    hist_sim = 0.5
                # Convert to 0-1 range
                hist_sim = (hist_sim + 1) / 2
                similarities.append(hist_sim)
            
            # Average all similarities
            if similarities:
                return np.mean(similarities)
            return 0.5
        
        except Exception as e:
            print(f"Error comparing pixel stats: {e}")
            return 0.5
    
    def set_threshold(self, threshold):
        """Set confidence threshold for classification"""
        self.threshold = threshold
    
    def get_model_info(self):
        """Get model information"""
        return {
            'model_available': TF_AVAILABLE,
            'threshold': self.threshold,
            'model_path': self.model_path
        }

        return {
            'model_path': self.model_path,
            'threshold': self.threshold,
            'input_shape': (256, 128, 1),
            'parameters': params,
            'tensorflow_available': TF_AVAILABLE
        }
