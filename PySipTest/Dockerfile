

FROM python:3.9

RUN pip install PySIPio
RUN pip install scipy

COPY . /app

WORKDIR /app
CMD ["python3", "main.py"]