# ============================================================================
# Dockerfile for Student Performance Prediction System
# ============================================================================
# This Dockerfile builds a containerized Flask application for predicting
# student final exam scores using machine learning models.
#
# Build Command:
#   docker build -t student-performance:latest .
#
# Run Command:
#   docker run -p 5000:5000 student-performance:latest
#
# ============================================================================

# ============================================================================
# STAGE 1: Base Image
# ============================================================================
# Use official Python runtime as base image
# Alpine variant is smaller but may have compatibility issues with some packages
# Using slim variant for balance between size and compatibility
FROM python:3.13-slim

# ============================================================================
# METADATA
# ============================================================================
# Set labels for image documentation and identification
LABEL maintainer="Yash Badgujar <yashbadgujarofficial@gmail.com>"
LABEL description="Flask application for Student Performance Prediction using ML"
LABEL version="1.0"

# ============================================================================
# ENVIRONMENT VARIABLES
# ============================================================================
# Set Python to run in unbuffered mode (output appears immediately)
ENV PYTHONUNBUFFERED=1

# Disable pip cache to reduce image size
ENV PIP_NO_CACHE_DIR=1

# ============================================================================
# WORKING DIRECTORY
# ============================================================================
# Set the working directory inside the container
WORKDIR /app

# ============================================================================
# SYSTEM DEPENDENCIES
# ============================================================================
# Update package manager and install system-level dependencies
# Clean up apt cache to reduce image size
RUN apt-get update && apt-get install -y \
    # Essential build tools for compiling Python packages
    build-essential \
    # Git for version control (if needed)
    git \
    # Cleanup
    && rm -rf /var/lib/apt/lists/*

# ============================================================================
# COPY FILES
# ============================================================================
# Copy requirements file first (leverages Docker layer caching)
# This way, if only code changes, Docker doesn't need to reinstall dependencies
COPY requirements.txt .

# ============================================================================
# INSTALL PYTHON DEPENDENCIES
# ============================================================================
# Install Python packages from requirements.txt
# Using --no-cache-dir reduces image size
RUN pip install --no-cache-dir -r requirements.txt

# ============================================================================
# COPY APPLICATION CODE
# ============================================================================
# Copy entire application code into container
COPY . .

# ============================================================================
# PORT EXPOSURE
# ============================================================================
# Expose port 5000 (Flask default port)
# This informs Docker that the application listens on port 5000
# Note: This doesn't actually publish the port; use -p flag in 'docker run'
EXPOSE 5000

# ============================================================================
# HEALTH CHECK
# ============================================================================
# Define a health check to monitor container health
# Checks if the Flask app is responding to HTTP requests
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000').read()" \
    || exit 1

# ============================================================================
# CREATE NON-ROOT USER (SECURITY BEST PRACTICE)
# ============================================================================
# Create a non-root user to run the application
# This improves security by not running the app as root
RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app

# Switch to non-root user
USER appuser

# ============================================================================
# ENTRYPOINT
# ============================================================================
# Set the default command to run when container starts
# This runs the Flask application
CMD ["python", "application.py"]

# ============================================================================
# NOTES
# ============================================================================
# 1. Multi-stage builds are not used here since the application is simple
# 2. Dependencies are cached separately from code for faster rebuilds
# 3. Health check ensures container is running properly
# 4. Non-root user provides security benefits
# 5. Image size can be further reduced by using alpine base image if compatible
# ============================================================================
