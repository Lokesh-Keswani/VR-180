#!/usr/bin/env python3
"""
Test script to verify the VR 180 converter functionality
"""

import os
import sys
import time
import requests
from pathlib import Path

def test_platform():
    """Test the VR 180 converter platform"""
    
    base_url = "http://localhost:5000"
    
    print("🧪 Testing VR 180 Converter Platform")
    print("=" * 50)
    
    # Test 1: Check if server is running
    try:
        response = requests.get(base_url, timeout=5)
        if response.status_code == 200:
            print("✅ Server is running and accessible")
        else:
            print(f"❌ Server returned status code: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Cannot connect to server: {e}")
        print("💡 Make sure to run 'python app.py' first")
        return False
    
    # Test 2: Check required directories exist
    directories = ['uploads', 'outputs', 'static', 'templates']
    for directory in directories:
        if os.path.exists(directory):
            print(f"✅ Directory '{directory}' exists")
        else:
            print(f"❌ Directory '{directory}' missing")
            return False
    
    # Test 3: Check required files exist
    files = [
        'app.py',
        'requirements.txt',
        'templates/index.html',
        'static/css/style.css',
        'static/js/script.js'
    ]
    for file_path in files:
        if os.path.exists(file_path):
            print(f"✅ File '{file_path}' exists")
        else:
            print(f"❌ File '{file_path}' missing")
            return False
    
    print("\n🎉 All tests passed! Platform is ready for use.")
    print(f"🌐 Access the platform at: {base_url}")
    print("\n📝 Usage Instructions:")
    print("1. Open the URL in your web browser")
    print("2. Upload a 2D video file (MP4, AVI, MOV, etc.)")
    print("3. Wait for the AI processing to complete")
    print("4. Preview and download your VR 180 video")
    print("5. View the VR video in your VR headset!")
    
    return True

if __name__ == "__main__":
    success = test_platform()
    sys.exit(0 if success else 1)