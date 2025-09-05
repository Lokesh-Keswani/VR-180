#!/usr/bin/env python3
"""
VR 180 Video Converter - Production Runner
"""

import os
import sys
from app import app

def main():
    """Main entry point for the application"""
    
    # Set environment variables for production
    os.environ.setdefault('FLASK_ENV', 'production')
    
    # Get port from environment or default to 5000
    port = int(os.environ.get('PORT', 5000))
    
    # Get host from environment or default to localhost
    host = os.environ.get('HOST', '0.0.0.0')
    
    print("=" * 60)
    print("🎬 VR 180 Video Converter")
    print("=" * 60)
    print(f"🌐 Server starting on http://{host}:{port}")
    print("📁 Upload folder: uploads/")
    print("📁 Output folder: outputs/")
    print("📝 Ready to convert 2D videos to VR 180!")
    print("=" * 60)
    
    try:
        # Run the Flask application
        app.run(
            host=host,
            port=port,
            debug=False,
            threaded=True
        )
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()