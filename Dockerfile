# Use Python 3.10 slim version as base image
FROM python:3.10-slim

# Set working directory inside the container
WORKDIR /app

# Copy dependency file and install Python packages
COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code into the container
COPY app app

# Run the Flask app
CMD ["python", "app/app.py"]
