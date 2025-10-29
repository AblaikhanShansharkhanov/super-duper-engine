FROM python:3.10-slim
WORKDIR /opt/dagster/app

COPY . . 
COPY requirements.txt .

RUN pip install -r requirements.txt

EXPOSE 4000

CMD ["dagster", "api", "grpc", "-h", "0.0.0.0", "-p", "4000", "-f", "repo.py"]
