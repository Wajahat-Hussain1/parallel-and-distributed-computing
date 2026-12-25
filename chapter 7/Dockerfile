FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir flask
COPY grade_service.py .
EXPOSE 5000
CMD ["python", "grade_service.py"]
