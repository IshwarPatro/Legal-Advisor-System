# Use official Python 3.9 slim base image
FROM python:3.9-slim

# Set working directory inside the container
WORKDIR /app

# Copy requirements.txt into the container
COPY requirements.txt .

# Install system-level dependencies required by PyMuPDF, FAISS, etc.
RUN apt-get update && apt-get install -y \
    build-essential \
    libgl1-mesa-glx \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies from requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy all project files into the container
COPY . .

# Expose port 8501 for Streamlit
EXPOSE 8501

# Run the Streamlit app with server configuration to listen on all interfaces
CMD ["streamlit", "run", "Streamlit/app_lora.py", "--server.port=8501", "--server.address=0.0.0.0", "--server.enableCORS=false"]
