#!/usr/bin/env python3
"""
VR 180 Video Validator - Check if a video is properly formatted for VR
"""

import cv2
import os
import sys

def validate_vr_video(video_path):
    """Validate if a video file is properly formatted for VR 180"""
    
    print("🔍 VR 180 Video Validator")
    print("=" * 40)
    
    if not os.path.exists(video_path):
        print(f"❌ Error: File '{video_path}' not found")
        return False
    
    try:
        # Open video file
        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            print(f"❌ Error: Cannot open video file")
            return False
        
        # Get video properties
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = cap.get(cv2.CAP_PROP_FPS)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        print(f"📐 Video Properties:")
        print(f"   Resolution: {width}x{height}")
        print(f"   Aspect Ratio: {width/height:.2f}:1")
        print(f"   FPS: {fps:.1f}")
        print(f"   Total Frames: {total_frames}")
        
        # Check aspect ratio for VR 180 (should be 2:1)
        aspect_ratio = width / height
        if abs(aspect_ratio - 2.0) < 0.1:
            print("✅ Aspect Ratio: Correct for VR 180 (2:1)")
            vr_format = True
        else:
            print(f"❌ Aspect Ratio: Not VR 180 format (expected ~2:1, got {aspect_ratio:.2f}:1)")
            vr_format = False
        
        # Read first frame to check side-by-side format
        ret, frame = cap.read()
        if ret:
            # Split frame into left and right halves
            mid_point = width // 2
            left_half = frame[:, :mid_point]
            right_half = frame[:, mid_point:]
            
            # Calculate difference between left and right halves
            diff = cv2.absdiff(left_half, right_half)
            avg_diff = diff.mean()
            
            print(f"\n🎭 Stereoscopic Analysis:")
            if avg_diff > 5:  # Threshold for detecting differences
                print(f"✅ Stereoscopic: Detected differences between left/right views (diff: {avg_diff:.1f})")
                stereo_format = True
            else:
                print(f"❌ Stereoscopic: No significant differences detected (diff: {avg_diff:.1f})")
                stereo_format = False
        else:
            print("❌ Error: Cannot read video frame")
            stereo_format = False
        
        cap.release()
        
        # Overall assessment
        print(f"\n🎯 VR 180 Validation Result:")
        if vr_format and stereo_format:
            print("✅ VALID VR 180 VIDEO")
            print("   This video should work properly in VR headsets!")
            print("\n📱 How to Test:")
            print("   • Meta Quest: Transfer to device, open with Gallery app")
            print("   • Mobile VR: Use YouTube VR or VR video player apps")
            print("   • Desktop VR: Open with DeoVR, SteamVR, or Oculus app")
            return True
        else:
            print("❌ NOT A VALID VR 180 VIDEO")
            if not vr_format:
                print("   • Aspect ratio is not 2:1 (side-by-side format)")
            if not stereo_format:
                print("   • No stereoscopic differences detected")
            print("\n💡 Possible Issues:")
            print("   • Video was not converted properly")
            print("   • Original 2D video might not have depth information")
            print("   • Conversion algorithm needs adjustment")
            return False
    
    except Exception as e:
        print(f"❌ Error validating video: {str(e)}")
        return False

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python validate_vr.py <video_file_path>")
        print("Example: python validate_vr.py outputs/vr180_example.mp4")
        sys.exit(1)
    
    video_path = sys.argv[1]
    is_valid = validate_vr_video(video_path)
    sys.exit(0 if is_valid else 1)

