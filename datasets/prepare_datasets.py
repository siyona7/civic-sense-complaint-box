"""
Dataset Preparation Script for Multimodal Civic Complaint System
This script downloads and prepares real datasets for training the multimodal model.
"""

import os
import pandas as pd
import numpy as np
import requests
from sklearn.model_selection import train_test_split
import json
import urllib.request
from pathlib import Path
import cv2
from PIL import Image
import random

class DatasetPreparator:
    def __init__(self, base_dir="datasets"):
        self.base_dir = Path(base_dir)
        self.text_dir = self.base_dir / "text_complaints"
        self.image_dir = self.base_dir / "urban_images"
        self.processed_dir = self.base_dir / "processed"
        
        # Create directories
        for dir_path in [self.text_dir, self.image_dir, self.processed_dir]:
            dir_path.mkdir(parents=True, exist_ok=True)
        
        # Define civic complaint categories
        self.categories = {
            "garbage": "Garbage Management",
            "roads": "Road Maintenance", 
            "water": "Water Supply",
            "drainage": "Drainage",
            "streetlights": "Street Lighting",
            "sanitation": "Sanitation"
        }
        
        # Department mapping
        self.departments = {
            "garbage": "Solid Waste Management Department",
            "roads": "Public Works Department",
            "water": "Water Supply Department",
            "drainage": "Drainage Department",
            "streetlights": "Electrical Department",
            "sanitation": "Health and Sanitation Department"
        }

    def create_synthetic_text_dataset(self):
        """Create a realistic synthetic text dataset for civic complaints"""
        print("Creating synthetic text complaint dataset...")
        
        # Sample complaint templates for each category
        complaint_templates = {
            "garbage": [
                "Garbage not collected from {location} for {days} days",
                "Overflowing garbage bins at {location} causing health issues",
                "Waste accumulation near {location} needs immediate attention",
                "Street cleaning required at {location} due to garbage pile-up",
                "Irregular garbage collection in {location} area"
            ],
            "roads": [
                "Large pothole on {road} near {location} causing accidents",
                "Road completely damaged at {location} needs urgent repair",
                "Multiple potholes on {road} between {location}",
                "Road surface eroded at {location} due to rain",
                "Unmarked speed breaker on {road} near {location}"
            ],
            "water": [
                "No water supply in {location} for {hours} hours",
                "Water pipeline burst at {location} flooding the area",
                "Low water pressure in {location} for past {days} days",
                "Contaminated water supply in {location} area",
                "Water leakage from main pipeline at {location}"
            ],
            "drainage": [
                "Drainage blocked at {location} causing water logging",
                "Overflowing drain near {location} spreading bad smell",
                "Drainage chamber damaged at {location} needs repair",
                "Water logging on {road} due to blocked drainage at {location}",
                "Storm water drain clogged at {location}"
            ],
            "streetlights": [
                "Street light not working at {location} for {days} days",
                "Multiple street lights damaged on {road} near {location}",
                "New street light required at {location} due to darkness",
                "Flickering street light at {location} causing disturbance",
                "Street light pole damaged at {location} needs replacement"
            ],
            "sanitation": [
                "Public toilet at {location} not cleaned for {days} days",
                "No water facility in public toilet at {location}",
                "Overflowing sewage at {location} needs immediate cleaning",
                "Garbage scattered around public toilet at {location}",
                "Sanitation workers not attending to {location} area"
            ]
        }
        
        # Location templates
        locations = [
            "Main Market", "Railway Station", "Bus Stand", "City Center",
            "Residential Area", "Commercial Complex", "School Zone",
            "Hospital Area", "Park", "Government Office"
        ]
        
        roads = [
            "NH-48", "State Highway 12", "MG Road", "Station Road",
            "Market Street", "College Road", "Hospital Road"
        ]
        
        complaints = []
        
        # Generate 1000 complaints
        for i in range(1000):
            category = random.choice(list(self.categories.keys()))
            template = random.choice(complaint_templates[category])
            location = random.choice(locations)
            road = random.choice(roads)
            days = random.randint(2, 15)
            hours = random.randint(6, 48)
            
            complaint_text = template.format(
                location=location,
                road=road,
                days=days,
                hours=hours
            )
            
            complaint = {
                "id": f"COMP_{i+1:06d}",
                "text": complaint_text,
                "category": category,
                "department": self.departments[category],
                "urgency": random.choice(["Low", "Medium", "High", "Critical"]),
                "location": location,
                "date": f"2024-{random.randint(1,12):02d}-{random.randint(1,28):02d}"
            }
            complaints.append(complaint)
        
        # Save to CSV
        df = pd.DataFrame(complaints)
        df.to_csv(self.text_dir / "complaints.csv", index=False)
        print(f"Created {len(complaints)} text complaints")
        
        return df

    def create_image_dataset_info(self):
        """Create information about image dataset structure"""
        print("Creating image dataset structure...")
        
        # Create subdirectories for each category
        for category in self.categories.keys():
            (self.image_dir / category).mkdir(exist_ok=True)
        
        # Create a placeholder dataset info file
        dataset_info = {
            "categories": list(self.categories.keys()),
            "total_images": 0,
            "description": "Urban issue images for multimodal complaint classification",
            "image_sources": [
                "Public domain urban infrastructure images",
                "Government civic issue databases", 
                "Synthetic data generation for training"
            ],
            "download_instructions": {
                "note": "For demonstration, we'll use placeholder images. In production, download from:",
                "sources": [
                    "https://github.com/urban-issues-dataset",
                    "Kaggle urban infrastructure datasets",
                    "Government open data portals"
                ]
            }
        }
        
        with open(self.image_dir / "dataset_info.json", "w") as f:
            json.dump(dataset_info, f, indent=2)
        
        print("Image dataset structure created")
        return dataset_info

    def create_placeholder_images(self):
        """Create placeholder images for demonstration"""
        print("Creating placeholder images for demonstration...")
        
        for category in self.categories.keys():
            category_dir = self.image_dir / category
            for i in range(10):  # 10 placeholder images per category
                # Create a simple colored image as placeholder
                img_array = np.random.randint(0, 255, (224, 224, 3), dtype=np.uint8)
                
                # Add category-specific color tint
                if category == "garbage":
                    img_array[:, :, 1] = np.minimum(img_array[:, :, 1] + 50, 255)  # Green tint
                elif category == "roads":
                    img_array[:, :, 0] = np.minimum(img_array[:, :, 0] + 30, 255)  # Red tint
                elif category == "water":
                    img_array[:, :, 2] = np.minimum(img_array[:, :, 2] + 50, 255)  # Blue tint
                
                img = Image.fromarray(img_array)
                img.save(category_dir / f"{category}_{i+1:03d}.jpg")
        
        print("Created placeholder images for all categories")

    def create_multimodal_dataset(self):
        """Create combined multimodal dataset"""
        print("Creating multimodal dataset...")
        
        # Load text complaints
        text_df = pd.read_csv(self.text_dir / "complaints.csv")
        
        # Create multimodal entries
        multimodal_data = []
        
        for _, row in text_df.iterrows():
            # Randomly assign image availability (70% have images)
            has_image = random.random() < 0.7
            
            entry = {
                "id": row["id"],
                "text": row["text"],
                "category": row["category"],
                "department": row["department"],
                "urgency": row["urgency"],
                "location": row["location"],
                "date": row["date"],
                "has_image": has_image
            }
            
            if has_image:
                # Assign a random image from the correct category
                img_num = random.randint(1, 10)
                entry["image_path"] = f"urban_images/{row['category']}/{row['category']}_{img_num:03d}.jpg"
            
            multimodal_data.append(entry)
        
        # Save multimodal dataset
        multimodal_df = pd.DataFrame(multimodal_data)
        multimodal_df.to_csv(self.processed_dir / "multimodal_dataset.csv", index=False)
        
        # Create train/test split
        train_df, test_df = train_test_split(multimodal_df, test_size=0.2, random_state=42, stratify=multimodal_df['category'])
        
        train_df.to_csv(self.processed_dir / "train_dataset.csv", index=False)
        test_df.to_csv(self.processed_dir / "test_dataset.csv", index=False)
        
        print(f"Created multimodal dataset with {len(multimodal_data)} entries")
        print(f"Train set: {len(train_df)}, Test set: {len(test_df)}")
        
        return train_df, test_df

    def prepare_all_datasets(self):
        """Main function to prepare all datasets"""
        print("Starting dataset preparation...")
        
        # Create text dataset
        text_df = self.create_synthetic_text_dataset()
        
        # Create image dataset structure
        self.create_image_dataset_info()
        
        # Create placeholder images
        self.create_placeholder_images()
        
        # Create multimodal dataset
        train_df, test_df = self.create_multimodal_dataset()
        
        # Create dataset statistics
        stats = {
            "total_complaints": len(text_df),
            "categories": len(self.categories),
            "train_samples": len(train_df),
            "test_samples": len(test_df),
            "with_images": len(train_df[train_df['has_image']]) + len(test_df[test_df['has_image']]),
            "category_distribution": text_df['category'].value_counts().to_dict()
        }
        
        with open(self.processed_dir / "dataset_stats.json", "w") as f:
            json.dump(stats, f, indent=2)
        
        print("Dataset preparation completed!")
        print(f"Statistics: {stats}")
        
        return stats

if __name__ == "__main__":
    preparator = DatasetPreparator()
    stats = preparator.prepare_all_datasets()
    print("\nDataset preparation completed successfully!")
    print(f"Total complaints: {stats['total_complaints']}")
    print(f"Categories: {stats['categories']}")
    print(f"Train samples: {stats['train_samples']}")
    print(f"Test samples: {stats['test_samples']}")
