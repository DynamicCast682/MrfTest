

FROM python:3.9

RUN pip install websockets

COPY ./connect.py /app/connect.py

WORKDIR /app
CMD ["python3", "connect.py"]