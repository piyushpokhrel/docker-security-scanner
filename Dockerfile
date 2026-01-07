FROM python:3.11-slim
# Do NOT store secrets in the image
# Inject API_KEY at runtime using docker -e or secrets manager
COPY . /app
WORKDIR /app
RUN pip install -r requirements.txt
CMD ["python", "app.py"]
