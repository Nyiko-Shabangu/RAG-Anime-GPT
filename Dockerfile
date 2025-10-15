# Use a slim Python base image
FROM python:3.12-slim

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application files
COPY main.py .
COPY animevector.py .

# The ChromaDB will be created inside the container, so we don't copy it.

# Command to run the application
CMD ["streamlit", "run", "main.py"]