# Use Python 3.11 slim image as base
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies if needed
RUN apt-get update && apt-get install -y --no-install-recommends \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements (we'll create this or install directly)
# Install Python dependencies
RUN pip install --no-cache-dir flask requests python-dotenv

# Copy the Python script
COPY ecobee2prom_converter_client.py .

# Copy the .env file (must exist in build context)
COPY .env .

# Copy example.json from mock_data directory
COPY mock_data/example.json ./example.json

# Expose the port the Flask app runs on
EXPOSE 5002

# Set environment variable for Flask
ENV FLASK_APP=ecobee2prom_converter_client.py
ENV FLASK_ENV=production

# Run the application
CMD ["python", "ecobee2prom_converter_client.py"]
