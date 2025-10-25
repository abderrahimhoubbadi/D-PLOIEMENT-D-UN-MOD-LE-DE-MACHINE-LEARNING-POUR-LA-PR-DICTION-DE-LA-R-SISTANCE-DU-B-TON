# Use an official Python runtime as a parent image
FROM python:3.12-slim

# Set the working directory in the container
WORKDIR /ML_project

# Copy the entire project directory into the container
COPY . /ML_project

# Install the Python dependencies
RUN pip install --no-cache-dir -r /ML_project/API/requirements.txt

# Expose the port the app runs on
EXPOSE 8080

# Run the Flask app
CMD ["python", "/ML_project/API/api.py"]

