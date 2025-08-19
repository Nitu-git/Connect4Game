# Use Python 3.9 or later
FROM python:3.9


WORKDIR /c4

# Copy dependencies first and install them
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code
COPY connect4.py ./

# Set environment variable to prevent buffering
ENV PYTHONUNBUFFERED=1

# Run the application
CMD ["python", "connect4.py"]
