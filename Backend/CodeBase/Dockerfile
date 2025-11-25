# Use an official Python runtime as a parent image
FROM python:3.12-slim-bullseye

# Set the working directory in the container
WORKDIR /app

# Copy the current directory contents into the container at /app
COPY . /app

# Update package list and install dependencies including supervisor
RUN apt-get update -y && \
    apt-get install -y awscli ffmpeg libsm6 libxext6 unzip supervisor && \
    pip install --no-cache-dir -r requirements.txt && \
    rm -rf /var/lib/apt/lists/*  # Clean up to reduce image size

# Copy the supervisord configuration file into the container
COPY supervisord.conf /etc/supervisor/conf.d/supervisord.conf

# Set the environment variable for Python path (if needed: required for gunicorn)
ENV PYTHONPATH="/app/src"

# Command to start supervisord, which will then start the Flask app
CMD ["supervisord", "-c", "/etc/supervisor/conf.d/supervisord.conf"]