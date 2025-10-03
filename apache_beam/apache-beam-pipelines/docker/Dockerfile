FROM apache/beam_python3.8_sdk:latest

# Set the working directory
WORKDIR /usr/local/beam

# Copy the requirements file
COPY pipelines/python/requirements.txt .

# Install the Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the source code
COPY pipelines/python/src/pipelines ./src/pipelines

# Set the entry point for the Docker container
ENTRYPOINT ["python", "./src/pipelines/main.py"]