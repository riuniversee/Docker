FROM python:3.10-slim
WORKDIR /app
# Perbaiki baris ini 👇
COPY web/app.py .
COPY web/requirements.txt .
RUN pip install -r requirements.txt
EXPOSE 80
CMD ["python", "app.py"]