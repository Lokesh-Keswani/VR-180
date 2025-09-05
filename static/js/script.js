// Global variables
let currentJobId = null;
let processingInterval = null;

// DOM elements
const uploadSection = document.getElementById('uploadSection');
const processingSection = document.getElementById('processingSection');
const resultsSection = document.getElementById('resultsSection');
const errorSection = document.getElementById('errorSection');

const uploadArea = document.getElementById('uploadArea');
const fileInput = document.getElementById('fileInput');
const uploadBtn = document.getElementById('uploadBtn');

const progressFill = document.getElementById('progressFill');
const progressText = document.getElementById('progressText');
const frameInfo = document.getElementById('frameInfo');
const timeRemaining = document.getElementById('timeRemaining');

const previewVideo = document.getElementById('previewVideo');
const videoSource = document.getElementById('videoSource');
const downloadBtn = document.getElementById('downloadBtn');
const newConversionBtn = document.getElementById('newConversionBtn');
const retryBtn = document.getElementById('retryBtn');
const errorMessage = document.getElementById('errorMessage');

// Processing steps
const steps = {
    step1: document.getElementById('step1'),
    step2: document.getElementById('step2'),
    step3: document.getElementById('step3'),
    step4: document.getElementById('step4')
};

// Event listeners
document.addEventListener('DOMContentLoaded', function() {
    initializeEventListeners();
});

function initializeEventListeners() {
    // File input events
    uploadBtn.addEventListener('click', () => fileInput.click());
    fileInput.addEventListener('change', handleFileSelect);
    
    // Drag and drop events
    uploadArea.addEventListener('dragover', handleDragOver);
    uploadArea.addEventListener('dragleave', handleDragLeave);
    uploadArea.addEventListener('drop', handleDrop);
    uploadArea.addEventListener('click', () => fileInput.click());
    
    // Button events
    downloadBtn.addEventListener('click', handleDownload);
    newConversionBtn.addEventListener('click', resetToUpload);
    retryBtn.addEventListener('click', resetToUpload);
}

// File handling functions
function handleFileSelect(event) {
    const file = event.target.files[0];
    if (file) {
        uploadFile(file);
    }
}

function handleDragOver(event) {
    event.preventDefault();
    uploadArea.classList.add('drag-over');
}

function handleDragLeave(event) {
    event.preventDefault();
    uploadArea.classList.remove('drag-over');
}

function handleDrop(event) {
    event.preventDefault();
    uploadArea.classList.remove('drag-over');
    
    const files = event.dataTransfer.files;
    if (files.length > 0) {
        uploadFile(files[0]);
    }
}

// Upload and processing functions
async function uploadFile(file) {
    // Validate file type
    const allowedTypes = ['video/mp4', 'video/avi', 'video/mov', 'video/mkv', 'video/webm', 'video/x-msvideo'];
    if (!allowedTypes.some(type => file.type.startsWith('video/'))) {
        showError('Please select a valid video file.');
        return;
    }
    
    // Validate file size (500MB limit)
    if (file.size > 500 * 1024 * 1024) {
        showError('File size must be less than 500MB.');
        return;
    }
    
    // Show processing section
    showSection('processing');
    setStepActive('step1');
    
    // Create form data
    const formData = new FormData();
    formData.append('file', file);
    
    try {
        const response = await fetch('/upload', {
            method: 'POST',
            body: formData
        });
        
        const result = await response.json();
        
        if (response.ok) {
            currentJobId = result.job_id;
            setStepCompleted('step1');
            setStepActive('step2');
            startProgressMonitoring();
        } else {
            throw new Error(result.error || 'Upload failed');
        }
    } catch (error) {
        showError(`Upload failed: ${error.message}`);
    }
}

async function startProgressMonitoring() {
    if (!currentJobId) return;
    
    processingInterval = setInterval(async () => {
        try {
            const response = await fetch(`/status/${currentJobId}`);
            const status = await response.json();
            
            if (response.ok) {
                updateProgress(status);
            } else {
                throw new Error(status.error || 'Failed to get status');
            }
        } catch (error) {
            clearInterval(processingInterval);
            showError(`Processing failed: ${error.message}`);
        }
    }, 1000); // Check every second
}

function updateProgress(status) {
    const progress = status.progress || 0;
    
    // Update progress bar
    progressFill.style.width = `${progress}%`;
    progressText.textContent = `${progress}%`;
    
    // Update frame info
    if (status.current_frame && status.total_frames) {
        frameInfo.textContent = `${status.current_frame}/${status.total_frames}`;
        
        // Calculate estimated time remaining (optimized for faster processing)
        const remainingFrames = status.total_frames - status.current_frame;
        const averageTimePerFrame = 0.03; // Optimized: 0.03 seconds per frame (much faster!)
        const remainingSeconds = remainingFrames * averageTimePerFrame;
        timeRemaining.textContent = formatTime(remainingSeconds);
    }
    
    // Update processing steps based on progress
    if (progress > 0 && progress < 25) {
        setStepActive('step2');
    } else if (progress >= 25 && progress < 75) {
        setStepCompleted('step2');
        setStepActive('step3');
    } else if (progress >= 75 && progress < 100) {
        setStepCompleted('step3');
        setStepActive('step4');
    }
    
    // Handle completion
    if (status.status === 'completed') {
        clearInterval(processingInterval);
        setStepCompleted('step4');
        showResults();
    } else if (status.status === 'error') {
        clearInterval(processingInterval);
        showError(status.error || 'Processing failed');
    }
}

function showResults() {
    if (!currentJobId) return;
    
    // Set video source for preview
    videoSource.src = `/preview/${currentJobId}`;
    previewVideo.load();
    
    // Show results section
    showSection('results');
}

async function handleDownload() {
    if (!currentJobId) return;
    
    try {
        const response = await fetch(`/download/${currentJobId}`);
        
        if (response.ok) {
            const blob = await response.blob();
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `vr180_video_${Date.now()}.mp4`;
            document.body.appendChild(a);
            a.click();
            document.body.removeChild(a);
            window.URL.revokeObjectURL(url);
        } else {
            throw new Error('Download failed');
        }
    } catch (error) {
        showError(`Download failed: ${error.message}`);
    }
}

// UI helper functions
function showSection(sectionName) {
    // Hide all sections
    uploadSection.classList.add('hidden');
    processingSection.classList.add('hidden');
    resultsSection.classList.add('hidden');
    errorSection.classList.add('hidden');
    
    // Show requested section
    switch (sectionName) {
        case 'upload':
            uploadSection.classList.remove('hidden');
            break;
        case 'processing':
            processingSection.classList.remove('hidden');
            break;
        case 'results':
            resultsSection.classList.remove('hidden');
            break;
        case 'error':
            errorSection.classList.remove('hidden');
            break;
    }
}

function setStepActive(stepId) {
    Object.values(steps).forEach(step => {
        step.classList.remove('active');
    });
    if (steps[stepId]) {
        steps[stepId].classList.add('active');
    }
}

function setStepCompleted(stepId) {
    if (steps[stepId]) {
        steps[stepId].classList.remove('active');
        steps[stepId].classList.add('completed');
    }
}

function resetSteps() {
    Object.values(steps).forEach(step => {
        step.classList.remove('active', 'completed');
    });
}

function showError(message) {
    errorMessage.querySelector('p').textContent = message;
    showSection('error');
    
    // Clear any ongoing processing
    if (processingInterval) {
        clearInterval(processingInterval);
        processingInterval = null;
    }
}

function resetToUpload() {
    // Clear current job
    currentJobId = null;
    
    // Reset file input
    fileInput.value = '';
    
    // Reset progress
    progressFill.style.width = '0%';
    progressText.textContent = '0%';
    frameInfo.textContent = '0/0';
    timeRemaining.textContent = 'Calculating...';
    
    // Reset steps
    resetSteps();
    
    // Clear any intervals
    if (processingInterval) {
        clearInterval(processingInterval);
        processingInterval = null;
    }
    
    // Show upload section
    showSection('upload');
}

// Utility functions
function formatTime(seconds) {
    if (seconds < 60) {
        return `${Math.round(seconds)}s`;
    } else if (seconds < 3600) {
        const minutes = Math.floor(seconds / 60);
        const remainingSeconds = Math.round(seconds % 60);
        return `${minutes}m ${remainingSeconds}s`;
    } else {
        const hours = Math.floor(seconds / 3600);
        const minutes = Math.floor((seconds % 3600) / 60);
        return `${hours}h ${minutes}m`;
    }
}

// Add some visual feedback for better UX
function addVisualFeedback() {
    // Add ripple effect to buttons
    const buttons = document.querySelectorAll('button');
    buttons.forEach(button => {
        button.addEventListener('click', function(e) {
            const ripple = document.createElement('span');
            const rect = this.getBoundingClientRect();
            const size = Math.max(rect.width, rect.height);
            const x = e.clientX - rect.left - size / 2;
            const y = e.clientY - rect.top - size / 2;
            
            ripple.style.width = ripple.style.height = size + 'px';
            ripple.style.left = x + 'px';
            ripple.style.top = y + 'px';
            ripple.classList.add('ripple');
            
            this.appendChild(ripple);
            
            setTimeout(() => {
                ripple.remove();
            }, 600);
        });
    });
}

// Initialize visual feedback when DOM is loaded
document.addEventListener('DOMContentLoaded', addVisualFeedback);

// Add CSS for ripple effect
const style = document.createElement('style');
style.textContent = `
    button {
        position: relative;
        overflow: hidden;
    }
    
    .ripple {
        position: absolute;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.6);
        pointer-events: none;
        transform: scale(0);
        animation: ripple-animation 0.6s linear;
    }
    
    @keyframes ripple-animation {
        to {
            transform: scale(2);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);