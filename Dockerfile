# Use official Python slim base image
FROM python:3.11-slim

# Install curl and build essentials (needed for faiss and system dependencies)
RUN apt-get update && apt-get install -y curl build-essential && rm -rf /var/lib/apt/lists/*

# Set working directory inside the container
WORKDIR /app

# Copy requirements.txt and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all project files into the container
COPY . .

# Set environment variable placeholder for OpenAI API key
ENV OPENAI_API_KEY=your_openai_api_key_here

# Run Streamlit app on port 8501 accessible externally
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]

# Default command runs curl to check OpenAI API then your python test script
#CMD ["bash", "-c", "curl -k -H \"Authorization: Bearer $OPENAI_API_KEY\" https://api.openai.com/v1/models && python test_openai_api.py"]
