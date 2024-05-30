FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt requirements.txt
RUN pip3 install -r requirements.txt

COPY . .

ENTRYPOINT ["streamlit", "run", "app_sync.py", "--server.address=0.0.0.0"]
