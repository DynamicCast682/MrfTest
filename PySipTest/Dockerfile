

FROM python:3.10.12

RUN pip3 install PySIPio
RUN pip3 install scipy

COPY . /app

WORKDIR /app
CMD ["python3", "main.py"]