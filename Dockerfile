    # Use the official Python base image
    FROM python:3.11-slim

    # Set the working directory inside the container
    WORKDIR /app

    # Copy the requirements file into the container
    COPY requirements.txt .
    # Install the Python dependencies
    RUN pip install --upgrade pip
    RUN pip install -r requirements.txt

    # Copy the application code into the container
    COPY . .
    # Expose the FastAPI app's default port (8000)
    EXPOSE 8000
    # Command to run the FastAPI app using uvicorn
    CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]