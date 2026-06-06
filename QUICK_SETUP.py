#!/usr/bin/env python3
"""
🚀 QUICK SETUP - Portfolio Demo Preparation

This script helps you quickly set up the portfolio demonstration.
Run this to prepare everything for showing to recruiters.

Author: [Your Name]
"""

import os
import subprocess
import time
import requests
from pathlib import Path

class QuickSetup:
    def __init__(self):
        self.base_dir = Path.cwd()
        self.backend_dir = self.base_dir / "backend"
        self.frontend_dir = self.base_dir / "frontend"
        
    def print_header(self, title):
        """Print formatted header"""
        print("\n" + "="*80)
        print(f"🚀 {title}")
        print("="*80)
        
    def print_step(self, step, description):
        """Print step indicator"""
        print(f"\n📋 Step {step}: {description}")
        print("-"*60)
        
    def check_prerequisites(self):
        """Check if prerequisites are installed"""
        self.print_step(1, "Checking Prerequisites")
        
        # Check Python
        try:
            import sys
            python_version = sys.version_info
            print(f"✅ Python: {python_version.major}.{python_version.minor}.{python_version.micro}")
        except:
            print("❌ Python not found")
            return False
        
        # Check Node.js
        try:
            result = subprocess.run(['node', '--version'], capture_output=True, text=True)
            if result.returncode == 0:
                print(f"✅ Node.js: {result.stdout.strip()}")
            else:
                print("❌ Node.js not found")
                return False
        except:
            print("❌ Node.js not found")
            return False
        
        # Check npm
        try:
            result = subprocess.run(['npm', '--version'], capture_output=True, text=True)
            if result.returncode == 0:
                print(f"✅ npm: {result.stdout.strip()}")
            else:
                print("❌ npm not found")
                return False
        except:
            print("❌ npm not found")
            return False
        
        # Check required directories
        required_dirs = ['backend', 'frontend', 'datasets']
        for dir_name in required_dirs:
            dir_path = self.base_dir / dir_name
            if dir_path.exists():
                print(f"✅ Directory exists: {dir_name}")
            else:
                print(f"❌ Directory missing: {dir_name}")
                return False
        
        # Check test image
        test_image = self.base_dir / 'test_image.jpg'
        if test_image.exists():
            print("✅ Test image exists")
        else:
            print("⚠️ Test image missing (will create a placeholder)")
            self.create_placeholder_image()
        
        return True
    
    def create_placeholder_image(self):
        """Create a placeholder test image"""
        try:
            from PIL import Image, ImageDraw, ImageFont
            
            # Create a simple test image
            img = Image.new('RGB', (400, 300), color='lightblue')
            draw = ImageDraw.Draw(img)
            
            # Add text
            try:
                font = ImageFont.truetype("arial.ttf", 20)
            except:
                font = ImageFont.load_default()
            
            text = "TEST IMAGE\nPortfolio Demo"
            bbox = draw.textbbox((0, 0), text, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            
            x = (400 - text_width) // 2
            y = (300 - text_height) // 2
            
            draw.text((x, y), text, fill='black', font=font)
            
            # Save image
            img.save('test_image.jpg', 'JPEG', quality=95)
            print("✅ Created placeholder test image")
            
        except ImportError:
            print("❌ PIL not installed, cannot create placeholder image")
            print("💡 Install with: pip install Pillow")
        except Exception as e:
            print(f"❌ Error creating placeholder image: {e}")
    
    def setup_backend(self):
        """Setup backend dependencies and train model"""
        self.print_step(2, "Setting Up Backend")
        
        try:
            # Install backend dependencies
            print("📦 Installing backend dependencies...")
            result = subprocess.run(['pip', 'install', '-r', 'requirements.txt'], 
                                  cwd=self.backend_dir, capture_output=True, text=True)
            
            if result.returncode == 0:
                print("✅ Backend dependencies installed")
            else:
                print("❌ Backend dependencies installation failed")
                print(f"Error: {result.stderr}")
                return False
            
            # Train model
            print("🤖 Training AI model...")
            train_script = self.backend_dir / "training" / "train_model_simple.py"
            
            try:
                result = subprocess.run(['python', str(train_script)], 
                                      cwd=self.backend_dir, capture_output=True, text=True)
                
                if result.returncode == 0:
                    print("✅ AI model trained successfully")
                else:
                    print("⚠️ Model training failed (using existing model)")
                    print(f"Error: {result.stderr}")
            except Exception as e:
                print(f"⚠️ Model training error: {e}")
            
            return True
            
        except Exception as e:
            print(f"❌ Backend setup error: {e}")
            return False
    
    def setup_frontend(self):
        """Setup frontend dependencies"""
        self.print_step(3, "Setting Up Frontend")
        
        try:
            # Install frontend dependencies
            print("📦 Installing frontend dependencies...")
            result = subprocess.run(['npm', 'install'], 
                                  cwd=self.frontend_dir, capture_output=True, text=True)
            
            if result.returncode == 0:
                print("✅ Frontend dependencies installed")
                return True
            else:
                print("❌ Frontend dependencies installation failed")
                print(f"Error: {result.stderr}")
                return False
                
        except Exception as e:
            print(f"❌ Frontend setup error: {e}")
            return False
    
    def start_backend_server(self):
        """Start backend server"""
        self.print_step(4, "Starting Backend Server")
        
        try:
            print("🚀 Starting backend server on port 8002...")
            
            # Start server in background
            server_script = f"""
import sys
sys.path.append('{self.backend_dir}')
from api.main import app
import uvicorn
uvicorn.run(app, host='127.0.0.1', port=8002)
"""
            
            process = subprocess.Popen(['python', '-c', server_script], 
                                     cwd=self.base_dir,
                                     stdout=subprocess.PIPE, 
                                     stderr=subprocess.PIPE,
                                     text=True)
            
            # Wait for server to start
            print("⏳ Waiting for server to start...")
            time.sleep(5)
            
            # Check if server is running
            try:
                response = requests.get('http://localhost:8002/', timeout=5)
                if response.status_code == 200:
                    print("✅ Backend server is running")
                    return process
                else:
                    print("❌ Backend server not responding")
                    return None
            except:
                print("❌ Backend server not accessible")
                return None
                
        except Exception as e:
            print(f"❌ Error starting backend server: {e}")
            return None
    
    def run_portfolio_demo(self):
        """Run the portfolio demonstration"""
        self.print_step(5, "Running Portfolio Demo")
        
        try:
            print("🎯 Starting portfolio demonstration...")
            
            # Run demo script
            demo_script = self.base_dir / 'PORTFOLIO_DEMO.py'
            
            if demo_script.exists():
                result = subprocess.run(['python', str(demo_script)], 
                                      cwd=self.base_dir, text=True)
                
                if result.returncode == 0:
                    print("✅ Portfolio demo completed successfully")
                else:
                    print("⚠️ Portfolio demo had some issues")
                    print(f"Output: {result.stdout}")
                    print(f"Error: {result.stderr}")
            else:
                print("❌ Portfolio demo script not found")
            
        except Exception as e:
            print(f"❌ Error running portfolio demo: {e}")
    
    def show_next_steps(self):
        """Show next steps for the user"""
        self.print_step(6, "Next Steps")
        
        print("🎉 Setup Complete! Here's what to do next:")
        print()
        print("1. 📱 **Frontend Application**:")
        print("   - Open new terminal")
        print("   - Run: cd frontend && npm start")
        print("   - Open: http://localhost:3000")
        print()
        print("2. 🎯 **Portfolio Demo**:")
        print("   - Run: python PORTFOLIO_DEMO.py")
        print("   - Shows complete system functionality")
        print()
        print("3. 📄 **Generated PDFs**:")
        print("   - Check for DEMO_*_report.pdf files")
        print("   - These demonstrate the report generation")
        print()
        print("4. 📚 **Documentation**:")
        print("   - Read: README_PORTFOLIO.md")
        print("   - Review: PORTFOLIO_PROJECT_SETUP.md")
        print()
        print("5. 🚀 **Ready for Recruiters**:")
        print("   - Backend: http://localhost:8002")
        print("   - Frontend: http://localhost:3000")
        print("   - Demo: python PORTFOLIO_DEMO.py")
        print()
        print("💡 **Pro Tips**:")
        print("   - Have the demo script ready to run")
        print("   - Show the generated PDF reports")
        print("   - Explain the AI classification logic")
        print("   - Discuss the technical architecture")
        print("   - Talk about performance optimizations")
    
    def run_complete_setup(self):
        """Run complete setup process"""
        self.print_header("🚀 PORTFOLIO DEMO QUICK SETUP")
        
        print("👋 Welcome! This script will set up your portfolio demonstration.")
        print("🎯 It will prepare everything for showing to recruiters.")
        
        # Step 1: Check prerequisites
        if not self.check_prerequisites():
            print("❌ Prerequisites not met. Please install missing requirements.")
            return
        
        # Step 2: Setup backend
        if not self.setup_backend():
            print("❌ Backend setup failed.")
            return
        
        # Step 3: Setup frontend
        if not self.setup_frontend():
            print("❌ Frontend setup failed.")
            return
        
        # Step 4: Start backend server
        backend_process = self.start_backend_server()
        
        if not backend_process:
            print("❌ Backend server failed to start.")
            return
        
        try:
            # Step 5: Run portfolio demo
            self.run_portfolio_demo()
            
            # Step 6: Show next steps
            self.show_next_steps()
            
        finally:
            # Clean up backend process
            if backend_process:
                print("\n🛑 Stopping backend server...")
                backend_process.terminate()
                backend_process.wait()
                print("✅ Backend server stopped")
        
        self.print_header("🎉 SETUP COMPLETE!")
        
        print("🚀 Your portfolio demonstration is ready!")
        print("💼 You can now show this to recruiters with confidence!")
        print()
        print("📞 **Contact me** to discuss how I can bring these skills to your team!")

if __name__ == "__main__":
    setup = QuickSetup()
    setup.run_complete_setup()
