# VR 180 Video Converter

Transform your 2D videos into immersive VR 180 experiences using AI-powered depth estimation and stereoscopic rendering.

## 🎬 Live Demo

**Platform URL:** `http://localhost:5000` (when running locally)

## ✨ Features

- **Easy Upload**: Drag and drop or browse to upload 2D videos
- **AI Processing**: Automatic depth estimation and stereoscopic conversion
- **Real-time Progress**: Live progress tracking with visual feedback
- **VR Preview**: Preview your converted video before downloading
- **Multiple Formats**: Support for MP4, AVI, MOV, MKV, WMV, FLV, WebM
- **VR Compatible**: Output optimized for VR headsets (Meta Quest, etc.)

## 🚀 Quick Start

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application**:
   ```bash
   python app.py
   ```

3. **Open in browser**:
   Visit `http://localhost:5000`

## 🎯 How It Works

1. **Upload**: Select your 2D video file (up to 500MB)
2. **Processing**: AI analyzes depth and creates stereoscopic views
3. **Conversion**: Generates VR 180 side-by-side video format
4. **Download**: Get your immersive VR video ready for headsets

## 🔧 Technical Architecture

### Backend (Python Flask)
- **Depth Estimation**: Computer vision techniques for depth map generation
- **Stereoscopic Rendering**: Creates left and right eye views
- **VR 180 Formatting**: Side-by-side video output for VR compatibility
- **Progress Tracking**: Real-time processing status updates

### Frontend (HTML/CSS/JavaScript)
- **Responsive Design**: Works on desktop and mobile devices
- **Interactive UI**: Drag-and-drop upload with visual feedback
- **Progress Visualization**: Step-by-step processing indicators
- **Video Preview**: Built-in player for result verification

## 📱 Viewing VR 180 Videos

### Meta Quest/Quest 2
- Transfer the video file to your Quest device
- Open with the built-in Gallery app
- Select VR 180 viewing mode

### Mobile VR
- Use YouTube VR app or compatible VR video players
- Ensure 180° stereoscopic mode is selected

### Desktop VR
- Open with SteamVR, Oculus app, or specialized players like DeoVR
- Configure for 180° side-by-side stereoscopic format

## 📋 Supported Formats

### Input Requirements
- **Formats**: MP4, AVI, MOV, MKV, WMV, FLV, WebM
- **Size Limit**: 500MB maximum
- **Resolution**: Any standard video resolution

### Output Format
- **Format**: MP4 (H.264)
- **Layout**: Side-by-side stereoscopic
- **Field of View**: 180 degrees
- **Compatibility**: VR headsets and 360° video players

## 🚀 Deployment

The platform includes configuration files for multiple deployment options:

- **Railway**: `railway.json`
- **Render**: `render.yaml`
- **Heroku**: `Procfile`
- **Vercel**: `vercel.json`

See `DEPLOYMENT.md` for detailed deployment instructions.

## 🔍 User Flow

1. **Landing Page**: Clean, modern interface with clear call-to-action
2. **Upload**: Drag-and-drop or click to select video file
3. **Processing**: Real-time progress with 4-step visual indicator
4. **Preview**: Watch converted VR 180 video in browser
5. **Download**: Get final VR-ready video file
6. **Instructions**: Clear guidance for VR viewing

## 💡 Technical Innovation

### Depth Estimation Algorithm
- **Edge Detection**: Canny edge detection for object boundaries
- **Distance Transform**: Depth calculation based on edge proximity
- **Gaussian Blur**: Noise reduction for smoother depth maps
- **Normalization**: Standardized depth values for consistent output

### Stereoscopic Rendering Process
1. **Depth Analysis**: Generate depth map from 2D frame
2. **Disparity Calculation**: Compute pixel shift for 3D effect
3. **Eye View Generation**: Create separate left and right eye perspectives
4. **Frame Combination**: Merge views into side-by-side format

## 🎨 User Experience Design

- **Modern UI**: Gradient backgrounds, smooth animations, clean typography
- **Progress Feedback**: Step-by-step visual indicators with completion states
- **Error Handling**: Graceful error messages with retry options
- **Responsive Design**: Works seamlessly on all devices
- **Visual Feedback**: Button ripple effects and hover animations

## 📊 Performance

- **Processing Speed**: Optimized OpenCV operations for fast conversion
- **Memory Management**: Efficient handling of large video files
- **Background Processing**: Non-blocking video conversion
- **Progress Updates**: Real-time status monitoring

## 🛠️ Development

### Local Development
```bash
python app.py
```

### Testing
```bash
python test_sample.py
```

### Production Deployment
```bash
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

## 📄 License

This project is provided for educational and demonstration purposes.

## 🤝 Contributing

This platform demonstrates modern web development practices for AI-powered video processing applications.