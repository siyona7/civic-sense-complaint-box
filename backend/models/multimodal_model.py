"""
Multimodal Model for Civic Complaint Classification
Combines text and image features for accurate classification
"""

import tensorflow as tf
from tensorflow.keras.layers import Input, Dense, Dropout, Concatenate, GlobalAveragePooling2D
from tensorflow.keras.models import Model
from tensorflow.keras.applications import ResNet50
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np
import cv2
import pickle
import os

class MultimodalComplaintClassifier:
    def __init__(self, num_classes=6, max_text_length=200, vocab_size=10000):
        self.num_classes = num_classes
        self.max_text_length = max_text_length
        self.vocab_size = vocab_size
        self.model = None
        self.text_vectorizer = None
        self.image_size = (224, 224)
        
        # Category mapping
        self.categories = ['garbage', 'roads', 'water', 'drainage', 'streetlights', 'sanitation']
        self.category_to_idx = {cat: idx for idx, cat in enumerate(self.categories)}
        self.idx_to_category = {idx: cat for cat, idx in self.category_to_idx.items()}
        
    def build_text_branch(self):
        """Build text processing branch using TF-IDF features"""
        # Input for text features (TF-IDF vector)
        text_input = Input(shape=(self.vocab_size,), name='text_input')
        
        # Dense layers for text processing
        x = Dense(512, activation='relu')(text_input)
        x = Dropout(0.3)(x)
        x = Dense(256, activation='relu')(x)
        x = Dropout(0.3)(x)
        x = Dense(128, activation='relu')(x)
        
        return text_input, x
    
    def build_image_branch(self):
        """Build image processing branch using ResNet50"""
        # Input for images
        image_input = Input(shape=self.image_size + (3,), name='image_input')
        
        # Load pre-trained ResNet50 without top layers
        base_model = ResNet50(weights='imagenet', include_top=False, input_tensor=image_input)
        
        # Freeze the base model layers
        for layer in base_model.layers:
            layer.trainable = False
        
        # Add custom layers on top
        x = base_model.output
        x = GlobalAveragePooling2D()(x)
        x = Dense(512, activation='relu')(x)
        x = Dropout(0.3)(x)
        x = Dense(256, activation='relu')(x)
        x = Dropout(0.3)(x)
        x = Dense(128, activation='relu')(x)
        
        return image_input, x
    
    def build_multimodal_model(self):
        """Build complete multimodal model"""
        # Build individual branches
        text_input, text_features = self.build_text_branch()
        image_input, image_features = self.build_image_branch()
        
        # Concatenate features
        concatenated = Concatenate()([text_features, image_features])
        
        # Add fusion layers
        x = Dense(512, activation='relu')(concatenated)
        x = Dropout(0.4)(x)
        x = Dense(256, activation='relu')(x)
        x = Dropout(0.3)(x)
        x = Dense(128, activation='relu')(x)
        x = Dropout(0.2)(x)
        
        # Output layer
        output = Dense(self.num_classes, activation='softmax', name='output')(x)
        
        # Create model
        self.model = Model(inputs=[text_input, image_input], outputs=output)
        
        # Compile model
        self.model.compile(
            optimizer='adam',
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )
        
        return self.model
    
    def prepare_text_vectorizer(self, texts):
        """Prepare TF-IDF vectorizer for text processing"""
        self.text_vectorizer = TfidfVectorizer(
            max_features=self.vocab_size,
            ngram_range=(1, 3),
            stop_words='english',
            lowercase=True,
            strip_accents='ascii'
        )
        
        # Fit on training texts
        self.text_vectorizer.fit(texts)
        
        return self.text_vectorizer
    
    def preprocess_text(self, texts):
        """Preprocess text data"""
        if self.text_vectorizer is None:
            raise ValueError("Text vectorizer not fitted. Call prepare_text_vectorizer first.")
        
        # Transform texts to TF-IDF vectors
        text_features = self.text_vectorizer.transform(texts).toarray()
        
        return text_features
    
    def preprocess_image(self, image_path):
        """Preprocess single image"""
        try:
            # Read and preprocess image
            img = cv2.imread(image_path)
            if img is None:
                # Create dummy image if file not found
                img = np.random.randint(0, 255, (224, 224, 3), dtype=np.uint8)
            
            # Resize and normalize
            img = cv2.resize(img, self.image_size)
            img = img.astype(np.float32) / 255.0
            
            return img
        except Exception as e:
            print(f"Error processing image {image_path}: {e}")
            # Return dummy image
            return np.random.rand(*self.image_size, 3).astype(np.float32)
    
    def preprocess_images_batch(self, image_paths):
        """Preprocess batch of images"""
        images = []
        for path in image_paths:
            img = self.preprocess_image(path)
            images.append(img)
        
        return np.array(images)
    
    def train(self, X_text_train, X_image_train, y_train, X_text_val, X_image_val, y_val, epochs=50, batch_size=32):
        """Train the multimodal model"""
        # Build model if not already built
        if self.model is None:
            self.build_multimodal_model()
        
        # Prepare text vectorizer
        self.prepare_text_vectorizer(X_text_train)
        
        # Preprocess text data
        X_text_train_processed = self.preprocess_text(X_text_train)
        X_text_val_processed = self.preprocess_text(X_text_val)
        
        # Preprocess image data
        X_image_train_processed = self.preprocess_images_batch(X_image_train)
        X_image_val_processed = self.preprocess_images_batch(X_image_val)
        
        # Convert labels to categorical
        y_train_cat = tf.keras.utils.to_categorical([self.category_to_idx[y] for y in y_train], num_classes=self.num_classes)
        y_val_cat = tf.keras.utils.to_categorical([self.category_to_idx[y] for y in y_val], num_classes=self.num_classes)
        
        # Train model
        history = self.model.fit(
            [X_text_train_processed, X_image_train_processed], y_train_cat,
            validation_data=([X_text_val_processed, X_image_val_processed], y_val_cat),
            epochs=epochs,
            batch_size=batch_size,
            callbacks=[
                tf.keras.callbacks.EarlyStopping(patience=10, restore_best_weights=True),
                tf.keras.callbacks.ReduceLROnPlateau(factor=0.5, patience=5)
            ]
        )
        
        return history
    
    def predict(self, text, image_path=None):
        """Predict category for single complaint"""
        if self.model is None:
            raise ValueError("Model not trained. Call train() first.")
        
        # Preprocess text
        text_processed = self.preprocess_text([text])
        
        # Preprocess image (dummy if not provided)
        if image_path:
            image_processed = self.preprocess_images_batch([image_path])
        else:
            image_processed = np.random.rand(1, *self.image_size, 3).astype(np.float32)
        
        # Make prediction
        prediction = self.model.predict([text_processed, image_processed], verbose=0)
        
        # Get predicted category and confidence
        predicted_idx = np.argmax(prediction[0])
        confidence = prediction[0][predicted_idx]
        predicted_category = self.idx_to_category[predicted_idx]
        
        return {
            'category': predicted_category,
            'confidence': float(confidence),
            'all_probabilities': {
                self.idx_to_category[i]: float(prob) 
                for i, prob in enumerate(prediction[0])
            }
        }
    
    def save_model(self, save_path):
        """Save the trained model and vectorizer"""
        if self.model is None:
            raise ValueError("No model to save")
        
        # Create directory if it doesn't exist
        os.makedirs(save_path, exist_ok=True)
        
        # Save Keras model
        self.model.save(os.path.join(save_path, 'multimodal_model.h5'))
        
        # Save text vectorizer
        with open(os.path.join(save_path, 'text_vectorizer.pkl'), 'wb') as f:
            pickle.dump(self.text_vectorizer, f)
        
        # Save category mappings
        mappings = {
            'category_to_idx': self.category_to_idx,
            'idx_to_category': self.idx_to_category,
            'categories': self.categories
        }
        
        with open(os.path.join(save_path, 'category_mappings.pkl'), 'wb') as f:
            pickle.dump(mappings, f)
        
        print(f"Model saved to {save_path}")
    
    def load_model(self, load_path):
        """Load a trained model"""
        # Load Keras model
        self.model = tf.keras.models.load_model(os.path.join(load_path, 'multimodal_model.h5'))
        
        # Load text vectorizer
        with open(os.path.join(load_path, 'text_vectorizer.pkl'), 'rb') as f:
            self.text_vectorizer = pickle.load(f)
        
        # Load category mappings
        with open(os.path.join(load_path, 'category_mappings.pkl'), 'rb') as f:
            mappings = pickle.load(f)
            self.category_to_idx = mappings['category_to_idx']
            self.idx_to_category = mappings['idx_to_category']
            self.categories = mappings['categories']
        
        print(f"Model loaded from {load_path}")
    
    def get_model_summary(self):
        """Get model architecture summary"""
        if self.model is None:
            self.build_multimodal_model()
        
        self.model.summary()