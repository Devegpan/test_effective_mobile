FROM python:3.11.15-slim
WORKDIR /app
COPY app.py .
RUN useradd -m -u 1000 -U -s /bin/bash backenduser && \
    chown -R backenduser:backenduser /app
USER backenduser
EXPOSE 8080
CMD ["python3", "app.py"]
