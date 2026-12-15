FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir google-genai faiss-cpu sentence-transformers python-dotenv
CMD ["python3", "agent.py"]
