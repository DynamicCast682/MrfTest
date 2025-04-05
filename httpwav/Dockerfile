

FROM python:3.10.12

RUN pip3 install fastapi uvicorn

COPY . /app

WORKDIR /app
CMD ["python3", "./httpwav/main.py"]