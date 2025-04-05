

FROM python:3.10.12

RUN apt update
RUN apt install -y gcc make gcc binutils build-essential -y

COPY . /app
WORKDIR /app

RUN wget https://github.com/pjsip/pjproject/archive/2.6.tar.gz 
RUN tar -zxvf 2.6.tar.gz 
WORKDIR pjproject-2.6 
RUN ./configure 
RUN make dep
RUN make
RUN make install
RUN ldconfig


# CMD ["python3", "main.py"]
CMD ["tail", "-f", "/dev/null"]