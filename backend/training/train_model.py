"""
Training Script for Multimodal Civic Complaint Classification
This script handles the complete training pipeline
"""

import os
import sys
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import json

# Add parent directory to path to import models
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models.multimodal_model import MultimodalComplaintClassifier

class ModelTrainer:
    def __init__(self, dataset_path="../datasets/processed"):
        self.dataset_path = Path(dataset_path)
        self.model_save_path = Path("../saved_models")
        self.model_save_path.mkdir(exist_ok=True)
        
        # Initialize classifier
        self.classifier = MultimodalComplaintClassifier()
        
        # Department mapping
        self.departments = {
            "garbage": "Solid Waste Management Department",
            "roads": "Public Works Department",
            "water": "Water Supply Department",
            "drainage": "Drainage Department",
            "streetlights": "Electrical Department",
            "sanitation": "Health and Sanitation Department"
        }
    
    def load_datasets(self):
        """Load training and testing datasets"""
        print("Loading datasets...")
        
        # Load training data
        train_df = pd.read_csv(self.dataset_path / "train_dataset.csv")
        test_df = pd.read_csv(self.dataset_path / "test_dataset.csv")
        
        print(f"Training samples: {len(train_df)}")
        print(f"Test samples: {len(test_df)}")
        
        return train_df, test_df
    
    def prepare_training_data(self, df):
        """Prepare data for training"""
        texts = []
        image_paths = []
        labels = []
        
        for _, row in df.iterrows():
            texts.append(row['text'])
            labels.append(row['category'])
            
            # Handle image paths
            if row['has_image'] and pd.notna(row.get('image_path')):
                image_paths.append(f"../datasets/{row['image_path']}")
            else:
                # Create dummy image path for text-only complaints
                image_paths.append(None)
        
        return texts, image_paths, labels
    
    def evaluate_model(self, test_texts, test_image_paths, test_labels):
        """Evaluate model performance"""
        print("Evaluating model...")
        
        predictions = []
        confidences = []
        
        for text, img_path in zip(test_texts, test_image_paths):
            result = self.classifier.predict(text, img_path)
            predictions.append(result['category'])
            confidences.append(result['confidence'])
        
        # Calculate accuracy
        accuracy = np.mean(np.array(predictions) == np.array(test_labels))
        avg_confidence = np.mean(confidences)
        
        print(f"Test Accuracy: {accuracy:.4f}")
        print(f"Average Confidence: {avg_confidence:.4f}")
        
        # Create confusion matrix data
        categories = self.classifier.categories
        confusion_data = {}
        for true_cat in categories:
            confusion_data[true_cat] = {}
            for pred_cat in categories:
                confusion_data[true_cat][pred_cat] = 0
        
        for true_label, pred_label in zip(test_labels, predictions):
            confusion_data[true_label][pred_label] += 1
        
        return {
            'accuracy': accuracy,
            'avg_confidence': avg_confidence,
            'confusion_matrix': confusion_data,
            'predictions': predictions,
            'confidences': confidences
        }
    
    def save_training_results(self, history, evaluation_results):
        """Save training history and evaluation results"""
        results = {
            'training_history': {
                'accuracy': [float(x) for x in history.history['accuracy']],
                'val_accuracy': [float(x) for x in history.history['val_accuracy']],
                'loss': [float(x) for x in history.history['loss']],
                'val_loss': [float(x) for x in history.history['val_loss']]
            },
            'evaluation': evaluation_results,
            'categories': self.classifier.categories,
            'departments': self.departments
        }
        
        with open(self.model_save_path / "training_results.json", "w") as f:
            json.dump(results, f, indent=2)
        
        print("Training results saved")
    
    def create_training_plots(self, history):
        """Create training visualization plots"""
        plt.figure(figsize=(15, 5))
        
        # Plot accuracy
        plt.subplot(1, 3, 1)
        plt.plot(history.history['accuracy'], label='Training Accuracy')
        plt.plot(history.history['val_accuracy'], label='Validation Accuracy')
        plt.title('Model Accuracy')
        plt.xlabel('Epoch')
        plt.ylabel('Accuracy')
        plt.legend()
        
        # Plot loss
        plt.subplot(1, 3, 2)
        plt.plot(history.history['loss'], label='Training Loss')
        plt.plot(history.history['val_loss'], label='Validation Loss')
        plt.title('Model Loss')
        plt.xlabel('Epoch')
        plt.ylabel('Loss')
        plt.legend()
        
        # Plot category distribution
        plt.subplot(1, 3, 3)
        category_counts = pd.Series(self.classifier.categories).value_counts()
        plt.bar(range(len(category_counts)), category_counts.values)
        plt.title('Category Distribution')
        plt.xlabel('Category')
        plt.ylabel('Count')
        plt.xticks(range(len(category_counts)), category_counts.index, rotation=45)
        
        plt.tight_layout()
        plt.savefig(self.model_save_path / "training_plots.png", dpi=300, bbox_inches='tight')
        plt.close()
        
        print("Training plots saved")
    
    def train_model(self):
        """Complete training pipeline"""
        print("Starting model training...")
        
        # Load datasets
        train_df, test_df = self.load_datasets()
        
        # Prepare training data
        print("Preparing training data...")
        train_texts, train_image_paths, train_labels = self.prepare_training_data(train_df)
        test_texts, test_image_paths, test_labels = self.prepare_training_data(test_df)
        
        # Create validation split from training data
        X_text_train, X_text_val, X_img_train, X_img_val, y_train, y_val = train_test_split(
            train_texts, train_image_paths, train_labels, 
            test_size=0.2, random_state=42, stratify=train_labels
        )
        
        print(f"Training set: {len(X_text_train)} samples")
        print(f"Validation set: {len(X_text_val)} samples")
        print(f"Test set: {len(test_texts)} samples")
        
        # Train the model
        print("Training multimodal model...")
        history = self.classifier.train(
            X_text_train, X_img_train, y_train,
            X_text_val, X_img_val, y_val,
            epochs=30,  # Reduced for faster training
            batch_size=16
        )
        
        # Evaluate model
        evaluation_results = self.evaluate_model(test_texts, test_image_paths, test_labels)
        
        # Save model
        print("Saving trained model...")
        self.classifier.save_model(str(self.model_save_path))
        
        # Save results and create plots
        self.save_training_results(history, evaluation_results)
        self.create_training_plots(history)
        
        print("Training completed successfully!")
        return history, evaluation_results
    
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
            result = self.classifier.predict(complaint["text"], complaint["image_path"])
            department = self.departments[result['category']]
            
            print(f"\nSample {i}:")
            print(f"Text: {complaint['text']}")
            print(f"Predicted Category: {result['category']}")
            print(f"Assigned Department: {department}")
            print(f"Confidence: {result['confidence']:.4f}")
            print(f"All Probabilities: {result['all_probabilities']}")

def main():
    """Main training function"""
    trainer = ModelTrainer()
    
    try:
        # Train the model
        history, evaluation_results = trainer.train_model()
        
        # Test single predictions
        trainer.test_single_prediction()
        
        print(f"\nTraining completed successfully!")
        print(f"Final test accuracy: {evaluation_results['accuracy']:.4f}")
        print(f"Average confidence: {evaluation_results['avg_confidence']:.4f}")
        
    except Exception as e:
        print(f"Training failed with error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
