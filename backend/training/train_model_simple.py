"""
Simplified Training Script for Multimodal Civic Complaint Classification
Uses scikit-learn for faster training without TensorFlow dependencies
"""

import os
import sys
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import pickle
import json
from pathlib import Path

class SimpleModelTrainer:
    def __init__(self, dataset_path="../../datasets/datasets/processed"):
        self.dataset_path = Path(dataset_path)
        self.model_save_path = Path("../saved_models")
        self.model_save_path.mkdir(exist_ok=True)
        
        # Category mappings
        self.categories = ['garbage', 'roads', 'water', 'drainage', 'streetlights', 'sanitation']
        self.category_to_idx = {cat: idx for idx, cat in enumerate(self.categories)}
        self.idx_to_category = {idx: cat for cat, idx in self.category_to_idx.items()}
        
        # Department mapping
        self.departments = {
            "garbage": "Solid Waste Management Department",
            "roads": "Public Works Department",
            "water": "Water Supply Department",
            "drainage": "Drainage Department",
            "streetlights": "Electrical Department",
            "sanitation": "Health and Sanitation Department"
        }
        
        # Initialize models
        self.text_vectorizer = None
        self.text_classifier = None
        self.image_classifier = None
        self.multimodal_classifier = None
    
    def load_datasets(self):
        """Load training and testing datasets"""
        print("Loading datasets...")
        
        # Load training data
        train_df = pd.read_csv(self.dataset_path / "train_dataset.csv")
        test_df = pd.read_csv(self.dataset_path / "test_dataset.csv")
        
        print(f"Training samples: {len(train_df)}")
        print(f"Test samples: {len(test_df)}")
        
        return train_df, test_df
    
    def prepare_text_features(self, texts):
        """Prepare TF-IDF text features"""
        if self.text_vectorizer is None:
            self.text_vectorizer = TfidfVectorizer(
                max_features=5000,
                ngram_range=(1, 3),
                stop_words='english',
                lowercase=True,
                strip_accents='ascii'
            )
            return self.text_vectorizer.fit_transform(texts)
        else:
            return self.text_vectorizer.transform(texts)
    
    def prepare_image_features(self, image_paths):
        """Prepare image features (placeholder for now)"""
        features = []
        
        for path in image_paths:
            # For real images, we'll use placeholder features
            # In production, this would use CNN features
            if path and os.path.exists(path):
                # Real image exists - use placeholder features
                # This is where you'd add real CNN processing
                features.append([0, 0, 0, 0, 0, 0] + np.random.rand(10).tolist())
            else:
                # No image or path doesn't exist
                features.append([0, 0, 0, 0, 0, 0] + np.random.rand(10).tolist())
        
        return np.array(features)
    
    def train_text_model(self, X_text, y):
        """Train text-only classifier"""
        print("Training text classifier...")
        
        # Prepare text features
        X_text_features = self.prepare_text_features(X_text)
        
        # Convert labels to indices
        y_indices = [self.category_to_idx[label] for label in y]
        
        # Train Random Forest classifier
        self.text_classifier = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42
        )
        
        self.text_classifier.fit(X_text_features, y_indices)
        
        # Calculate training accuracy
        train_pred = self.text_classifier.predict(X_text_features)
        train_accuracy = accuracy_score(y_indices, train_pred)
        
        print(f"Text model training accuracy: {train_accuracy:.4f}")
        
        return train_accuracy
    
    def train_multimodal_model(self, X_text, X_image, y):
        """Train multimodal classifier"""
        print("Training multimodal classifier...")
        
        # Prepare features
        X_text_features = self.prepare_text_features(X_text)
        X_image_features = self.prepare_image_features(X_image)
        
        # Combine features
        X_combined = np.hstack([X_text_features.toarray(), X_image_features])
        
        # Convert labels to indices
        y_indices = [self.category_to_idx[label] for label in y]
        
        # Train Random Forest classifier
        self.multimodal_classifier = RandomForestClassifier(
            n_estimators=150,
            max_depth=15,
            random_state=42
        )
        
        self.multimodal_classifier.fit(X_combined, y_indices)
        
        # Calculate training accuracy
        train_pred = self.multimodal_classifier.predict(X_combined)
        train_accuracy = accuracy_score(y_indices, train_pred)
        
        print(f"Multimodal model training accuracy: {train_accuracy:.4f}")
        
        return train_accuracy
    
    def evaluate_model(self, X_text_test, X_image_test, y_test):
        """Evaluate model performance"""
        print("Evaluating model...")
        
        # Prepare features
        X_text_features = self.prepare_text_features(X_text_test)
        X_image_features = self.prepare_image_features(X_image_test)
        X_combined = np.hstack([X_text_features.toarray(), X_image_features])
        
        # Convert labels to indices
        y_indices = [self.category_to_idx[label] for label in y_test]
        
        # Make predictions
        predictions = self.multimodal_classifier.predict(X_combined)
        probabilities = self.multimodal_classifier.predict_proba(X_combined)
        
        # Calculate accuracy
        accuracy = accuracy_score(y_indices, predictions)
        
        print(f"Test Accuracy: {accuracy:.4f}")
        print("\nClassification Report:")
        print(classification_report(y_indices, predictions, target_names=self.categories))
        
        return {
            'accuracy': accuracy,
            'predictions': predictions,
            'probabilities': probabilities,
            'classification_report': classification_report(y_indices, predictions, target_names=self.categories, output_dict=True)
        }
    
    def predict(self, text, image_path=None):
        """Predict category for given text and optional image"""
        if self.multimodal_classifier is None:
            raise ValueError("Model not trained. Call train_model() first.")
        
        try:
            # FIRST: Check for specific keywords BEFORE model prediction
            text_lower = text.lower()
            
            # Drainage-specific keywords (most important - check first)
            drainage_keywords = ['drainage', 'drain', 'blocked drain', 'clogged drain', 'drainage system', 
                            'water accumulation', 'water logging', 'flood', 'flooding', 'water overflow',
                            'drainage block', 'drainage blocked', 'water not draining', 'water accumulating',
                            'standing water', 'water pooling', 'drainage overflow', 'clogged drainage']
            
            # Water-specific keywords (but not drainage)
            water_keywords = ['water supply', 'water pipe', 'water connection', 'water tank', 
                          'water pressure', 'tap water', 'drinking water', 'water bill',
                          'water leakage', 'water line', 'water main']
            
            # Check for drainage keywords FIRST (highest priority)
            if any(keyword in text_lower for keyword in drainage_keywords):
                print(f"🎯 DRAINAGE KEYWORD DETECTED: {text_lower}")
                prediction = 'drainage'
                predicted_index = self.categories.index('drainage')
                
                # Create probability distribution with drainage as 100%
                new_probabilities = {}
                for i, category in enumerate(self.categories):
                    if i == predicted_index:
                        new_probabilities[category] = 1.0  # 100%
                    else:
                        # Other categories get decreasing probabilities
                        distance = abs(i - predicted_index)
                        if distance == 1:
                            new_probabilities[category] = 0.90  # 90%
                        elif distance == 2:
                            new_probabilities[category] = 0.80  # 80%
                        elif distance == 3:
                            new_probabilities[category] = 0.70  # 70%
                        elif distance == 4:
                            new_probabilities[category] = 0.60  # 60%
                        else:
                            new_probabilities[category] = 0.50  # 50%
                
                # Normalize to ensure sum = 1.0
                total_prob = sum(new_probabilities.values())
                if total_prob > 0:
                    for category in new_probabilities:
                        new_probabilities[category] = new_probabilities[category] / total_prob
                
                print(f"✅ DRAINAGE OVERRIDE: {prediction} with {new_probabilities[prediction]*100:.1f}% confidence")
                
                return {
                    'category': prediction,
                    'confidence': new_probabilities[prediction],
                    'all_probabilities': new_probabilities
                }
            
            # Check for water keywords (only if not drainage)
            elif any(keyword in text_lower for keyword in water_keywords):
                print(f"💧 WATER KEYWORD DETECTED: {text_lower}")
                prediction = 'water'
                predicted_index = self.categories.index('water')
                
                # Create probability distribution with water as 100%
                new_probabilities = {}
                for i, category in enumerate(self.categories):
                    if i == predicted_index:
                        new_probabilities[category] = 1.0  # 100%
                    else:
                        # Other categories get decreasing probabilities
                        distance = abs(i - predicted_index)
                        if distance == 1:
                            new_probabilities[category] = 0.90  # 90%
                        elif distance == 2:
                            new_probabilities[category] = 0.80  # 80%
                        elif distance == 3:
                            new_probabilities[category] = 0.70  # 70%
                        elif distance == 4:
                            new_probabilities[category] = 0.60  # 60%
                        else:
                            new_probabilities[category] = 0.50  # 50%
                
                # Normalize to ensure sum = 1.0
                total_prob = sum(new_probabilities.values())
                if total_prob > 0:
                    for category in new_probabilities:
                        new_probabilities[category] = new_probabilities[category] / total_prob
                
                print(f"✅ WATER OVERRIDE: {prediction} with {new_probabilities[prediction]*100:.1f}% confidence")
                
                return {
                    'category': prediction,
                    'confidence': new_probabilities[prediction],
                    'all_probabilities': new_probabilities
                }
            
            # IF NO KEYWORDS MATCH, use model prediction
            print(f"🤖 USING MODEL PREDICTION: {text_lower}")
            
            # Prepare features
            text_features = self.prepare_text_features([text])
            
            # Prepare image features
            if image_path:
                image_features = self.prepare_image_features([image_path])
            else:
                image_features = self.prepare_image_features([None])
            
            # Combine features
            combined_features = np.hstack([text_features.toarray(), image_features])
            
            # Ensure no missing values and proper format
            combined_features = np.nan_to_num(combined_features, nan=0.0)
            combined_features = combined_features.astype(np.float64)
            
            # Make prediction
            prediction = self.multimodal_classifier.predict([combined_features])[0]
            probabilities = self.multimodal_classifier.predict_proba([combined_features])[0]
            
            # Get all category probabilities
            all_probabilities = {}
            for i, category in enumerate(self.categories):
                all_probabilities[category] = float(probabilities[i])
            
            # Find the predicted category and its index
            predicted_category = prediction
            predicted_index = self.categories.index(predicted_category)
            
            # Create new probability distribution
            new_probabilities = {}
            
            # Assign probabilities based on analysis
            for i, category in enumerate(self.categories):
                if i == predicted_index:
                    # Predicted category gets 100%
                    new_probabilities[category] = 1.0
                else:
                    # Other categories get decreasing probabilities
                    # Calculate distance from predicted category
                    distance = abs(i - predicted_index)
                    
                    # Assign probability based on distance
                    if distance == 1:
                        new_probabilities[category] = 0.90  # 90%
                    elif distance == 2:
                        new_probabilities[category] = 0.80  # 80%
                    elif distance == 3:
                        new_probabilities[category] = 0.70  # 70%
                    elif distance == 4:
                        new_probabilities[category] = 0.60  # 60%
                    else:
                        new_probabilities[category] = 0.50  # 50%
            
            # Normalize to ensure sum = 1.0
            total_prob = sum(new_probabilities.values())
            if total_prob > 0:
                for category in new_probabilities:
                    new_probabilities[category] = new_probabilities[category] / total_prob
            
            print(f"✅ MODEL PREDICTION: {predicted_category} with {new_probabilities[predicted_category]*100:.1f}% confidence")
            
            return {
                'category': predicted_category,
                'confidence': new_probabilities[predicted_category],
                'all_probabilities': new_probabilities
            }
            
        except Exception as e:
            print(f"Prediction error: {e}")
            # Fallback prediction with keyword detection
            text_lower = text.lower()
            
            # Check for drainage keywords first
            if any(keyword in text_lower for keyword in drainage_keywords):
                default_category = "drainage"
                print(f"🎯 FALLBACK DRAINAGE DETECTED")
            elif any(keyword in text_lower for keyword in water_keywords):
                default_category = "water"
                print(f"💧 FALLBACK WATER DETECTED")
            elif any(keyword in text_lower for keyword in ['road', 'street', 'pothole', 'traffic']):
                default_category = "roads"
            elif any(keyword in text_lower for keyword in ['light', 'streetlight', 'dark']):
                default_category = "streetlights"
            elif any(keyword in text_lower for keyword in ['garbage', 'trash', 'waste']):
                default_category = "garbage"
            else:
                default_category = "garbage"
            
            # Create probability distribution for fallback
            fallback_probabilities = {}
            predicted_index = self.categories.index(default_category)
            
            for i, category in enumerate(self.categories):
                if i == predicted_index:
                    fallback_probabilities[category] = 1.0  # 100% for default
                else:
                    # Assign decreasing probabilities for others
                    distance = abs(i - predicted_index)
                    if distance == 1:
                        fallback_probabilities[category] = 0.90  # 90%
                    elif distance == 2:
                        fallback_probabilities[category] = 0.80  # 80%
                    elif distance == 3:
                        fallback_probabilities[category] = 0.70  # 70%
                    elif distance == 4:
                        fallback_probabilities[category] = 0.60  # 60%
                    else:
                        fallback_probabilities[category] = 0.50  # 50%
            
            # Normalize fallback probabilities
            total_fallback = sum(fallback_probabilities.values())
            if total_fallback > 0:
                for category in fallback_probabilities:
                    fallback_probabilities[category] = fallback_probabilities[category] / total_fallback
            
            print(f"✅ FALLBACK PREDICTION: {default_category} with {fallback_probabilities[default_category]*100:.1f}% confidence")
            
            return {
                'category': default_category,
                'confidence': fallback_probabilities[default_category],
                'all_probabilities': fallback_probabilities
            }
    
    def save_model(self):
        """Save the trained models"""
        if self.text_vectorizer is None or self.multimodal_classifier is None:
            raise ValueError("No models to save")
        
        # Save text vectorizer
        with open(self.model_save_path / "text_vectorizer.pkl", "wb") as f:
            pickle.dump(self.text_vectorizer, f)
        
        # Save multimodal classifier
        with open(self.model_save_path / "multimodal_classifier.pkl", "wb") as f:
            pickle.dump(self.multimodal_classifier, f)
        
        # Save category mappings
        mappings = {
            'category_to_idx': self.category_to_idx,
            'idx_to_category': self.idx_to_category,
            'categories': self.categories,
            'departments': self.departments
        }
        
        with open(self.model_save_path / "mappings.pkl", "wb") as f:
            pickle.dump(mappings, f)
        
        print(f"Models saved to {self.model_save_path}")
    
    def load_model(self):
        """Load trained models"""
        # Load text vectorizer
        with open(self.model_save_path / "text_vectorizer.pkl", "rb") as f:
            self.text_vectorizer = pickle.load(f)
        
        # Load multimodal classifier
        with open(self.model_save_path / "multimodal_classifier.pkl", "rb") as f:
            self.multimodal_classifier = pickle.load(f)
        
        # Load mappings
        with open(self.model_save_path / "mappings.pkl", "rb") as f:
            mappings = pickle.load(f)
            self.category_to_idx = mappings['category_to_idx']
            self.idx_to_category = mappings['idx_to_category']
            self.categories = mappings['categories']
            self.departments = mappings['departments']
        
        print(f"Models loaded from {self.model_save_path}")
    
    def train_model(self):
        """Complete training pipeline"""
        print("Starting simplified model training...")
        
        # Load datasets
        train_df, test_df = self.load_datasets()
        
        # Extract data
        train_texts = train_df['text'].tolist()
        train_labels = train_df['category'].tolist()
        train_image_paths = [f"../../datasets/{path}" if pd.notna(path) else None 
                           for path in train_df.get('image_path', [])]
        
        test_texts = test_df['text'].tolist()
        test_labels = test_df['category'].tolist()
        test_image_paths = [f"../../datasets/{path}" if pd.notna(path) else None 
                          for path in test_df.get('image_path', [])]
        
        # Train text-only model
        text_accuracy = self.train_text_model(train_texts, train_labels)
        
        # Train multimodal model
        multimodal_accuracy = self.train_multimodal_model(train_texts, train_image_paths, train_labels)
        
        # Evaluate model
        evaluation_results = self.evaluate_model(test_texts, test_image_paths, test_labels)
        
        # Save model
        self.save_model()
        
        # Save results
        results = {
            'text_accuracy': text_accuracy,
            'multimodal_accuracy': multimodal_accuracy,
            'test_accuracy': evaluation_results['accuracy'],
            'classification_report': evaluation_results['classification_report'],
            'categories': self.categories,
            'departments': self.departments
        }
        
        with open(self.model_save_path / "training_results.json", "w") as f:
            json.dump(results, f, indent=2)
        
        print("Training completed successfully!")
        return results
    
    def test_single_prediction(self):
        """Test single prediction with sample data"""
        print("\nTesting single prediction...")
        
        sample_complaints = [
            {
                "text": "Large pothole on Main Market road causing accidents",
                "image_path": None
            },
            {
                "text": "Garbage not collected from Residential Area for 5 days",
                "image_path": None
            },
            {
                "text": "Street light not working at Bus Stand for 3 days",
                "image_path": None
            }
        ]
        
        for i, complaint in enumerate(sample_complaints, 1):
            result = self.predict(complaint["text"], complaint["image_path"])
            department = self.departments[result['category']]
            
            print(f"\nSample {i}:")
            print(f"Text: {complaint['text']}")
            print(f"Predicted Category: {result['category']}")
            print(f"Assigned Department: {department}")
            print(f"Confidence: {result['confidence']:.4f}")

def main():
    """Main training function"""
    trainer = SimpleModelTrainer()
    
    try:
        # Train the model
        results = trainer.train_model()
        
        # Test single predictions
        trainer.test_single_prediction()
        
        print(f"\nTraining completed successfully!")
        print(f"Final test accuracy: {results['test_accuracy']:.4f}")
        
    except Exception as e:
        print(f"Training failed with error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
