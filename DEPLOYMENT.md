# VR 180 Converter - Deployment Guide

This guide provides step-by-step instructions for deploying the VR 180 Video Converter platform.

## 🚀 Quick Deploy Options

### 1. Railway (Recommended)
[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/template/deploy)

**Steps:**
1. Click the Railway deploy button above
2. Connect your GitHub account
3. Railway will automatically use `railway.json` configuration
4. Get your live URL from Railway dashboard

### 2. Render
[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy)

**Steps:**
1. Create account at [render.com](https://render.com)
2. Connect your GitHub repository
3. Select "Web Service" deployment
4. Uses `render.yaml` for configuration
5. Free tier available with persistent storage

### 3. Heroku
```bash
heroku create your-vr-converter
git push heroku main
heroku open
```

## 🛠️ Local Development

### Prerequisites
- Python 3.11+ (Python 3.13 compatible)
- Git

### Setup
```bash
git clone <your-repo-url>
cd VR-180
pip install -r requirements.txt
python app.py
```

Visit `http://localhost:5000`

## 📋 Environment Variables

Set these in your deployment platform:

```bash
FLASK_ENV=production
PYTHONUNBUFFERED=1
PORT=8000  # Usually auto-set by platform
```

## 🔧 Configuration Files

- **`requirements.txt`**: Python dependencies (Python 3.13 compatible)
- **`Procfile`**: Heroku process definition
- **`railway.json`**: Railway deployment configuration
- **`render.yaml`**: Render deployment configuration
- **`vercel.json`**: Vercel serverless configuration
- **`runtime.txt`**: Python version specification

## 📁 Project Structure

```
VR-180/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Frontend HTML
├── static/
│   ├── css/style.css     # Styling
│   └── js/script.js      # Frontend JavaScript
├── uploads/              # Temporary upload storage
├── outputs/              # Processed video storage
├── Procfile              # Heroku configuration
├── railway.json          # Railway configuration
├── render.yaml           # Render configuration
├── vercel.json           # Vercel configuration
└── README.md             # Documentation
```

## 🎯 Features

- **AI-Powered Conversion**: Computer vision depth estimation
- **Real-time Progress**: Live processing updates
- **Drag & Drop Upload**: User-friendly file upload
- **VR Preview**: In-browser video preview
- **Multiple Formats**: Support for MP4, AVI, MOV, MKV, WMV, FLV, WebM
- **Responsive Design**: Works on all devices

## 🔒 Security

- File type validation
- File size limits (500MB)
- Secure filename handling
- Temporary file cleanup

## 📊 Performance

- Background video processing
- Memory-efficient operations
- Progress tracking
- Optimized for VR headsets

## 🎮 VR Compatibility

**Output Format**: Side-by-side stereoscopic VR 180
**Compatible Devices**:
- Meta Quest/Quest 2
- Mobile VR headsets
- Desktop VR (SteamVR, Oculus)
- 360° video players

## 🚨 Troubleshooting

### Common Issues

**Import Errors**:
- Ensure all dependencies are installed
- Check Python version compatibility

**Upload Failures**:
- Verify file format is supported
- Check file size (500MB limit)

**Processing Errors**:
- Monitor server logs
- Check available memory

### Support
- Check application logs in platform dashboard
- Test locally first
- Monitor resource usage

## 📈 Scaling

For high-traffic deployments:
- Use multiple worker processes
- Implement file cleanup routines
- Consider background job queues
- Monitor disk usage

## 🌐 Custom Domain

Most platforms support custom domains:
1. Add CNAME record: `your-domain.com` → `your-app.platform.app`
2. Configure in platform dashboard
3. SSL certificates auto-generated

## 📝 License

Educational and demonstration purposes.

---

**Ready to deploy?** Choose your platform above and start converting 2D videos to immersive VR experiences!