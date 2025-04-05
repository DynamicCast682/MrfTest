FROM drachtio/drachtio-freeswitch-mrf:latest

RUN apt update
RUN apt install nano -y

# RUN sed -i 's/<!-- <load module="mod_xml_curl"\/> -->/<load module="mod_xml_curl"\/>/g' /usr/local/freeswitch/conf/autoload_configs/modules.conf.xml

# COPY ./volume/generated/xml_curl.conf.xml /usr/local/freeswitch/conf/autoload_configs/xml_curl.conf.xml
# nano /usr/local/freeswitch/conf/autoload_configs/xml_curl.conf.xml

# COPY ./
# RUN apt update
# RUN apt install python3 -y
# RUN apt install python3-pip -y
# RUN apt install python3-venv -y
# RUN apt install python3-dev -y

# WORKDIR /opt/freeswitch_xml_service
# RUN python3 -m venv .venv
# RUN .venv/bin/python3 -m pip install flask psycopg2-binary



# COPY ./XmlService/config.py /opt/freeswitch_xml_service/config.py

# COPY ./volume/generated/freeswitch_xml.service /etc/systemd/system/freeswitch_xml.service

# RUN ls -l /usr/local/freeswitch/conf/autoload_configs/event_socket.conf.xml
# RUN sed -i 's/"0.0.0.0"/"127.0.0.1"/g' /usr/local/freeswitch/conf/autoload_configs/event_socket.conf.xml
# RUN apt-get update && apt-get install -y procps
# RUN apt install net-tools -y

# COPY ./volume/generated/external.xml /usr/local/freeswitch/conf/sip_profiles/external.xml
COPY ./volume/generated/beeline.xml /usr/local/freeswitch/conf/sip_profiles/external/beeline.xml
COPY ./volume/generated/sofia.conf.xml /usr/local/freeswitch/conf/autoload_configs/sofia.conf.xml
COPY ./volume/generated/vars.xml /usr/local/freeswitch/conf/vars.xml

# COPY ./volume/generated/beeline.xml /usr/local/freeswitch/conf/sip_profiles/beeline.xml

# COPY ./volume/generated/mrf.xml /usr/local/freeswitch/conf/sip_profiles/mrf.xml

# $${EXTERNAL_SIP_IP}
# CMD ["/usr/local/freeswitch/bin/freeswitch", "-nonat", "-nc"]
ENV EXTERNAL_SIP_IP=5.228.115.37
ENV EXTERNAL_RTP_IP=5.228.115.37
RUN sed -i 's/<param name="ext-sip-ip" value="\$\${local_ip_v4}"\/>/<param name="ext-sip-ip" value="\$\${external_sip_ip}"\/>/g' \
/usr/local/freeswitch/conf/sip_profiles/mrf.xml
RUN sed -i 's/<param name="ext-rtp-ip" value="\$\${local_ip_v4}"\/>/<param name="ext-rtp-ip" value="\$\${external_rtp_ip}"\/>/g' \
/usr/local/freeswitch/conf/sip_profiles/mrf.xml

# RUN sed -i 's/${sip_h_X-esl-outbound}/127.0.0.1:8040/g' /usr/local/freeswitch/conf/dialplan/mrf.xml

# RUN apt install python3 python3-dev python3-pip -y


# COPY ./volume/generated/scripts /scripts
# WORKDIR /scripts
# COPY ./volume/generated/script.py ./script.py


COPY ./volume/generated/default.xml /usr/local/freeswitch/conf/dialplan/default.xml

COPY ./audio_files /audio_files



# CMD ["python3", "script.py"]
CMD ["/usr/local/freeswitch/bin/freeswitch", "-nonat"]
# CMD ["tail", "-f", "/dev/null"]