FROM debian:10-slim

RUN apt update

RUN apt install --yes build-essential pkg-config uuid-dev zlib1g-dev libjpeg-dev libsqlite3-dev libcurl4-openssl-dev libpcre3-dev libspeexdsp-dev libldns-dev libedit-dev libtiff5-dev yasm libopus-dev libsndfile1-dev unzip libavformat-dev libswscale-dev liblua5.2-dev liblua5.2-0 cmake libpq-dev unixodbc-dev autoconf automake ntpdate libxml2-dev libpq-dev libpq5 sngrep lua5.2 lua5.2-doc libreadline-dev
RUN apt install git -y

WORKDIR /usr/local/src
RUN git clone https://github.com/freeswitch/spandsp.git
WORKDIR spandsp
RUN git checkout fs
RUN ./bootstrap.sh && ./configure && make && make install
RUN ldconfig

WORKDIR /usr/local/src
RUN apt install wget -y
RUN wget "https://github.com/freeswitch/sofia-sip/archive/master.tar.gz" -O sofia-sip.tar.gz
RUN tar -xvf sofia-sip.tar.gz
WORKDIR sofia-sip-master
RUN ./bootstrap.sh && ./configure && make && make install
RUN ldconfig

RUN apt update
RUN apt install build-essential cmake git
WORKDIR /usr/local/src
RUN git clone https://github.com/signalwire/libks.git
WORKDIR libks
RUN cmake . -DCMAKE_BUILD_TYPE=Debug
RUN make
RUN make install
RUN ldconfig

WORKDIR /usr/local/src
RUN wget https://www.surina.net/soundtouch/soundtouch-2.3.3.tar.gz
RUN tar -xvzf soundtouch-2.3.3.tar.gz
WORKDIR soundtouch
RUN ./bootstrap
RUN ./configure --enable-integer-samples
RUN make -j$(nproc)
RUN make install
RUN ldconfig

RUN apt-get install libshout3-dev -y
RUN apt-get install libmpg123-dev -y
RUN apt-get install libmp3lame-dev -y
RUN apt-get install libwebsockets-dev -y

WORKDIR /usr/local/src
RUN git clone https://github.com/creatorip1/drachtio-freeswitch-modules.git
RUN apt install python3 -y
RUN apt install python3-pip -y
RUN apt update
RUN apt upgrade -y

WORKDIR /usr/local/src


# RUN git clone -b v1.10.12 https://github.com/signalwire/freeswitch.git
# # RUN git clone -b v1.8 https://github.com/signalwire/freeswitch.git

# # cp /usr/local/src/freeswitch/configure.ac /usr/local/src/copydir/copy/configure.ac
# # cp /usr/local/src/freeswitch/modules.conf /usr/local/src/copydir/copy/modules.conf 
# # cp /usr/local/src/freeswitch/build/modules.conf.in /usr/local/src/copydir/copy/modules.conf.in

# COPY ./docker_volume/generated/configure.ac /usr/local/src/freeswitch/configure.ac
# COPY ./docker_volume/generated/modules.conf /usr/local/src/freeswitch/modules.conf
# COPY ./docker_volume/generated/modules.conf.in /usr/local/src/freeswitch/build/modules.conf.in

# WORKDIR freeswitch
# RUN cp -r /usr/local/src/drachtio-freeswitch-modules/modules/mod_audio_fork ./src/mod/asr_tts/
# RUN ./bootstrap.sh
# # RUN ./configure --prefix=/usr
# RUN ./configure
# RUN make
# RUN make install


RUN wget files.freeswitch.org/releases/freeswitch/freeswitch-1.10.12.-release.tar.gz
RUN tar -xzvf freeswitch-1.10.12.-release.tar.gz
COPY ./docker_volume/change.py change.py

RUN ldconfig
RUN apt install nano -y

WORKDIR freeswitch-1.10.12.-release
RUN cp -r /usr/local/src/drachtio-freeswitch-modules/modules/mod_audio_fork ./src/mod/asr_tts/

# cp ./modules.conf /copydir/modules1012relese.conf
# cp ./build/modules.conf.in /copydir/modules1012relese.conf.in
# cp ./configure.ac /copydir/configure1012relese.ac

# RUN python3 ../change.py release

RUN echo 1
COPY ./docker_volume/generated/modules1012relese.conf /usr/local/src/freeswitch-1.10.12.-release/modules.conf
COPY ./docker_volume/generated/modules1012relese.conf.in /usr/local/src/freeswitch-1.10.12.-release/modules.conf.in
COPY ./docker_volume/generated/configure1012relese.ac ./configure.ac

RUN apt install python3 python3-dev python3-pip

RUN autoreconf -f -i
# RUN ./configure --prefix=/usr
RUN ./configure
RUN make

RUN make install all
RUN sed -i 's/<!-- <load module="mod_python3"\/> -->/<load module="mod_python3"\/>/g' /usr/local/freeswitch/conf/autoload_configs/modules.conf.xml 


RUN rm -rf /etc/freeswitch
RUN rm -rf /usr/bin/fs_cli
RUN rm -rf /usr/sbin/freeswitch

RUN ln -s /usr/local/freeswitch/conf /etc/freeswitch
RUN ln -s /usr/local/freeswitch/bin/fs_cli /usr/bin/fs_cli
RUN ln -s /usr/local/freeswitch/bin/freeswitch /usr/sbin/freeswitch

RUN groupadd freeswitch
RUN adduser --quiet --system --home /usr/local/freeswitch --gecos 'FreeSWITCH open source softswitch' --ingroup freeswitch freeswitch --disabled-password
RUN chown -R freeswitch:freeswitch /usr/local/freeswitch/
RUN chmod -R ug=rwX,o= /usr/local/freeswitch/
RUN chmod -R u=rwx,g=rx /usr/local/freeswitch/bin/*

# RUN systemctl daemon-reload

# RUN systemctl enable freeswitch.service
# RUN systemctl start freeswitch.service

# WORKDIR /usr/local/src

RUN apt-get update
RUN apt install net-tools -y
COPY ./docker_volume/generated/event_socket.conf.xml /etc/freeswitch/autoload_configs/event_socket.conf.xml


WORKDIR /usr/local/src/freeswitch-1.10.12.-release/libs/esl
RUN make py3mod
WORKDIR python3

COPY ./docker_volume/generated/script.py ./script.py
COPY ./docker_volume/generated/test_input.raw ./test_input.raw

RUN pip3 install pydub
RUN pip3 install websockets

# RUN python3 script.py

CMD ["python3", "script.py"]
# CMD ["/usr/local/freeswitch/bin/freeswitch"]
# CMD ["tail", "-f", "/dev/null"]
