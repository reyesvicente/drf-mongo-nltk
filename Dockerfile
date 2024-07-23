# Dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY backend/requirements.txt .

RUN pip install -r requirements.txt

# Create nltk_data directory and download NLTK data
RUN mkdir -p /app/nltk_data
RUN python -m nltk.downloader -d /app/nltk_data punkt averaged_perceptron_tagger stopwords

COPY backend .

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
