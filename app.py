from flask import Flask, render_template, request, jsonify, send_from_directory, url_for
from werkzeug.utils import secure_filename
import os
import cv2
import numpy as np
import threading
import uuid
import json
from datetime import datetime
import shutil

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['OUTPUT_FOLDER'] = 'outputs'
app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024  # 500MB max file size

# Create necessary directories
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)
os.makedirs('static/css', exist_ok=True)
os.makedirs('static/js', exist_ok=True)
os.makedirs('templates', exist_ok=True)

# Global storage for processing status
processing_status = {}

ALLOWED_EXTENSIONS = {'mp4', 'avi', 'mov', 'mkv', 'wmv', 'flv', 'webm'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

class DepthEstimator:
    """Optimized depth estimation using fast computer vision techniques"""
    
    def __init__(self):
        self.initialized = True
        # Pre-compute kernels for better performance
        self.blur_kernel = (3, 3)  # Smaller kernel for speed
        self.median_kernel = 3     # Smaller kernel for speed
        self.prev_depth_map = None  # Cache for temporal consistency
        self.frame_skip_counter = 0
        
    def estimate_depth(self, frame):
        """Ultra-fast depth estimation using optimized CV operations"""
        # Use temporal coherence - recompute depth every 3 frames only
        self.frame_skip_counter += 1
        if self.prev_depth_map is not None and self.frame_skip_counter % 3 != 0:
            return self.prev_depth_map
        
        # Resize frame for faster processing if it's large
        height, width = frame.shape[:2]
        original_size = (width, height)
        
        if width > 480:  # Process at lower resolution for speed
            scale = 480 / width
            new_width = int(width * scale)
            new_height = int(height * scale)
            frame_small = cv2.resize(frame, (new_width, new_height), interpolation=cv2.INTER_LINEAR)
        else:
            frame_small = frame
            scale = 1.0
        
        # Convert to grayscale (faster on smaller frame)
        gray = cv2.cvtColor(frame_small, cv2.COLOR_BGR2GRAY)
        
        # Fast blur with smaller kernel
        blurred = cv2.GaussianBlur(gray, self.blur_kernel, 0)
        
        # Use Sobel instead of Canny for much faster edge detection
        sobel_x = cv2.Sobel(blurred, cv2.CV_64F, 1, 0, ksize=3)
        sobel_y = cv2.Sobel(blurred, cv2.CV_64F, 0, 1, ksize=3)
        sobel_combined = np.sqrt(sobel_x**2 + sobel_y**2)
        
        # Convert to uint8 and normalize
        depth_map = np.uint8(255 * sobel_combined / np.max(sobel_combined))
        
        # Invert so that edges (objects) appear closer
        depth_map = 255 - depth_map
        
        # Minimal smoothing for speed
        depth_map = cv2.medianBlur(depth_map, self.median_kernel)
        
        # Resize back to original size if we downscaled
        if scale != 1.0:
            depth_map = cv2.resize(depth_map, original_size, interpolation=cv2.INTER_LINEAR)
        
        # Cache the result
        self.prev_depth_map = depth_map
        
        return depth_map

def create_stereoscopic_frame(frame, depth_map, disparity_strength=0.015):
    """Fast stereoscopic frame creation using vectorized operations"""
    height, width = frame.shape[:2]
    
    # Normalize depth map (vectorized operation)
    depth_normalized = (depth_map.astype(np.float32) / 255.0) * 2.0 - 1.0
    
    # Calculate disparity with reduced strength for faster processing
    max_disparity = int(width * disparity_strength)
    disparity = (depth_normalized * max_disparity).astype(np.int32)
    
    # Create coordinate meshes for vectorized operations
    y_coords, x_coords = np.mgrid[0:height, 0:width]
    
    # Calculate shifted coordinates
    left_x_coords = np.clip(x_coords + disparity, 0, width - 1)
    right_x_coords = np.clip(x_coords - disparity, 0, width - 1)
    
    # Use advanced indexing for fast pixel mapping
    left_eye = frame[y_coords, left_x_coords]
    right_eye = frame[y_coords, right_x_coords]
    
    return left_eye, right_eye

def create_vr180_frame(left_eye, right_eye):
    """Combine left and right eye views into VR 180 side-by-side format"""
    # Resize frames to half width for side-by-side layout
    height, width = left_eye.shape[:2]
    left_resized = cv2.resize(left_eye, (width // 2, height))
    right_resized = cv2.resize(right_eye, (width // 2, height))
    
    # Combine side by side (left eye on left, right eye on right)
    vr180_frame = np.hstack([left_resized, right_resized])
    
    return vr180_frame

def process_video_to_vr180(input_path, output_path, job_id):
    """Optimized 2D to VR 180 video processing with performance improvements"""
    try:
        processing_status[job_id]['status'] = 'processing'
        processing_status[job_id]['progress'] = 0
        
        # Initialize depth estimator
        depth_estimator = DepthEstimator()
        
        # Open input video
        cap = cv2.VideoCapture(input_path)
        if not cap.isOpened():
            raise Exception("Could not open input video")
        
        # Get video properties
        fps = cap.get(cv2.CAP_PROP_FPS)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        
        # Set up video writer for VR 180 output with optimized codec
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        # Use hardware acceleration if available
        out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        frame_count = 0
        processing_status[job_id]['total_frames'] = total_frames
        
        print(f"🚀 Starting optimized VR 180 conversion: {total_frames} frames at {fps} FPS")
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            frame_count += 1
            
            # Fast depth estimation with caching
            depth_map = depth_estimator.estimate_depth(frame)
            
            # Create stereoscopic views (now vectorized)
            left_eye, right_eye = create_stereoscopic_frame(frame, depth_map)
            
            # Create VR 180 frame
            vr180_frame = create_vr180_frame(left_eye, right_eye)
            
            # Write frame
            out.write(vr180_frame)
            
            # Update progress
            progress = int((frame_count / total_frames) * 100)
            processing_status[job_id]['progress'] = progress
            processing_status[job_id]['current_frame'] = frame_count
            
            # Less frequent progress updates for better performance
            if frame_count % 15 == 0:  # Update every 15 frames
                print(f"⚡ Processing frame {frame_count}/{total_frames} ({progress}%) - Optimized speed!")
        
        # Clean up
        cap.release()
        out.release()
        
        processing_status[job_id]['status'] = 'completed'
        processing_status[job_id]['progress'] = 100
        processing_status[job_id]['output_file'] = os.path.basename(output_path)
        
        print(f"✅ Video processing completed! Processed {frame_count} frames.")
        
    except Exception as e:
        processing_status[job_id]['status'] = 'error'
        processing_status[job_id]['error'] = str(e)
        print(f"❌ Error processing video: {str(e)}")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if file and allowed_file(file.filename):
        # Generate unique job ID
        job_id = str(uuid.uuid4())
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        input_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{job_id}_{filename}")
        file.save(input_path)
        
        # Generate output filename
        output_filename = f"vr180_{job_id}.mp4"
        output_path = os.path.join(app.config['OUTPUT_FOLDER'], output_filename)
        
        # Initialize processing status
        processing_status[job_id] = {
            'status': 'queued',
            'progress': 0,
            'input_file': filename,
            'output_file': None,
            'created_at': datetime.now().isoformat()
        }
        
        # Start processing in background thread
        thread = threading.Thread(
            target=process_video_to_vr180,
            args=(input_path, output_path, job_id)
        )
        thread.daemon = True
        thread.start()
        
        return jsonify({
            'job_id': job_id,
            'status': 'queued',
            'message': 'Video upload successful. Processing started.'
        })
    
    return jsonify({'error': 'Invalid file type'}), 400

@app.route('/status/<job_id>')
def get_status(job_id):
    if job_id in processing_status:
        return jsonify(processing_status[job_id])
    return jsonify({'error': 'Job not found'}), 404

@app.route('/download/<job_id>')
def download_file(job_id):
    if job_id in processing_status and processing_status[job_id]['status'] == 'completed':
        output_file = processing_status[job_id]['output_file']
        return send_from_directory(app.config['OUTPUT_FOLDER'], output_file, as_attachment=True)
    return jsonify({'error': 'File not ready or job not found'}), 404

@app.route('/preview/<job_id>')
def preview_file(job_id):
    if job_id in processing_status and processing_status[job_id]['status'] == 'completed':
        output_file = processing_status[job_id]['output_file']
        return send_from_directory(app.config['OUTPUT_FOLDER'], output_file)
    return jsonify({'error': 'File not ready or job not found'}), 404

if __name__ == '__main__':
    app.run(debug=True, port=5000)