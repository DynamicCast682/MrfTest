
FROM python:3.9

RUN pip install flask psycopg2
WORKDIR /app
COPY ./service.py /app/service.py 

CMD ["python3.9", "service.py"]