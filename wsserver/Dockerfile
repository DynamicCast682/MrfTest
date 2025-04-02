

# FROM python:3.9

# RUN pip install websockets

# COPY ./main.py /app/main.py

# WORKDIR /app
# CMD ["python3", "main.py"]


FROM node:latest



COPY . /app

WORKDIR /app
RUN npm install

CMD ["node", "ws_server.js"]
