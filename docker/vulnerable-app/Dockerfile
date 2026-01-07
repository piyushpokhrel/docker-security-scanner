FROM python:3.7

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY app.py .

ENV API_KEY="HARDCODED_SECRET_123"

EXPOSE 5000
CMD ["python", "app.py"]
