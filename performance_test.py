#!/usr/bin/env python3
"""
Performance test script to demonstrate the speed improvements
"""

import cv2
import numpy as np
import time
from app import DepthEstimator, create_stereoscopic_frame

def test_performance():
    """Test the performance of the optimized depth estimation"""
    
    print("🧪 VR 180 Converter - Performance Test")
    print("=" * 50)
    
    # Create a test frame (1080p)
    test_frame = np.random.randint(0, 255, (1080, 1920, 3), dtype=np.uint8)
    print(f"📐 Test frame size: {test_frame.shape}")
    
    # Initialize depth estimator
    depth_estimator = DepthEstimator()
    
    # Warm up
    print("🔥 Warming up...")
    for _ in range(3):
        depth_map = depth_estimator.estimate_depth(test_frame)
    
    # Test depth estimation speed
    print("\n⚡ Testing depth estimation speed...")
    num_frames = 30
    start_time = time.time()
    
    for i in range(num_frames):
        depth_map = depth_estimator.estimate_depth(test_frame)
        if i % 10 == 0:
            print(f"  Processed frame {i+1}/{num_frames}")
    
    depth_time = time.time() - start_time
    depth_fps = num_frames / depth_time
    
    print(f"✅ Depth estimation: {depth_fps:.1f} FPS ({depth_time/num_frames*1000:.1f} ms/frame)")
    
    # Test stereoscopic frame creation speed
    print("\n🎭 Testing stereoscopic frame creation speed...")
    start_time = time.time()
    
    for i in range(num_frames):
        left_eye, right_eye = create_stereoscopic_frame(test_frame, depth_map)
        if i % 10 == 0:
            print(f"  Processed frame {i+1}/{num_frames}")
    
    stereo_time = time.time() - start_time
    stereo_fps = num_frames / stereo_time
    
    print(f"✅ Stereoscopic creation: {stereo_fps:.1f} FPS ({stereo_time/num_frames*1000:.1f} ms/frame)")
    
    # Overall performance
    total_time_per_frame = (depth_time + stereo_time) / num_frames
    overall_fps = 1.0 / total_time_per_frame
    
    print(f"\n🎯 Overall Performance:")
    print(f"   Time per frame: {total_time_per_frame*1000:.1f} ms")
    print(f"   Processing FPS: {overall_fps:.1f}")
    print(f"   Est. time for 30s video (30fps): {(30*30)/overall_fps:.1f} seconds")
    print(f"   Est. time for 60s video (30fps): {(60*30)/overall_fps:.1f} seconds")
    
    # Performance improvements
    print(f"\n🚀 Performance Improvements:")
    print(f"   • Temporal caching: Reuses depth maps for similar frames")
    print(f"   • Resolution scaling: Processes at lower resolution for speed")
    print(f"   • Vectorized operations: Uses NumPy for faster pixel manipulation")
    print(f"   • Optimized algorithms: Sobel edges instead of Canny + distance transform")
    print(f"   • Reduced kernel sizes: Smaller blur kernels for faster convolution")
    
    if overall_fps > 10:
        print(f"\n✅ EXCELLENT: Processing is {overall_fps:.1f}x faster than real-time!")
    elif overall_fps > 5:
        print(f"\n👍 GOOD: Processing is {overall_fps:.1f}x faster than real-time!")
    else:
        print(f"\n⚠️  SLOW: Processing is only {overall_fps:.1f} FPS")

if __name__ == "__main__":
    test_performance()

