#!/opt/freeswitch_xml_service/venv/bin/python3
from flask import Flask, Response, request
import xml.etree.ElementTree as ET
import psycopg2
import psycopg2.extras
import textwrap

app = Flask(__name__)

# Параметры подключения к удалённой базе данных
db_config = {
    'host': '45.139.79.154',
    'database': 'default_db',
    'user': 'gen_user',
    'password': ':GWXX~RZ7FN#Kl'
}

@app.route('/freeswitch/config/sofia', methods=['POST'])
def config():
    # Извлекаем параметры из запроса
    key_value = request.values.get('key_value')
    key_name = request.values.get('key_name')
    section_param = request.values.get('section')
    tag_name = request.values.get('tag_name')

    if key_value != 'sofia.conf' or key_name != 'name' or section_param != 'configuration' or tag_name != 'configuration':
        not_found_xml = textwrap.dedent('''\
            <?xml version="1.0" encoding="UTF-8" standalone="no"?>
            <document type="freeswitch/xml">
            <section name="result">
                <result status="not found" />
            </section>
            </document>
        ''')

        return Response(not_found_xml, mimetype='text/xml')

    try:
        # Подключаемся к бд
        connection = psycopg2.connect(**db_config)
        cursor = connection.cursor(cursor_factory=psycopg2.extras.DictCursor)

        # Извлекаем данные для всех активных транков
        cursor.execute("SELECT * FROM freeswitch_schema.sip_trunk WHERE is_active = TRUE")
        trunks = cursor.fetchall()
        cursor.close()
        connection.close()
    except Exception as e:
        trunks = []
        print("Database error:", e)

    # Формируем XML-ответ для FreeSWITCH
    freeswitch_document = ET.Element('document', type="freeswitch/xml")
    section = ET.SubElement(freeswitch_document, "section", name="configuration")
    configuration = ET.SubElement(section, "configuration", name="sofia.conf", description="Sofia Endpoint")

    global_settings = ET.SubElement(configuration, "global_settings")
    ET.SubElement(global_settings, "param", name="log-level", value="0")
    ET.SubElement(global_settings, "param", name="debug-presence", value="0")

    profiles = ET.SubElement(configuration, "profiles")
#    ET.SubElement(profiles, "X-PRE-PROCESS", cmd="include", data="../sip_profiles/*.xml")

    profile = ET.SubElement(profiles, "profile", name="SIP")
    settings = ET.SubElement(profile, "settings")
    gateways = ET.SubElement(profile, "gateways")

    # Для каждого транка создаём отдельный элемент <gateway>
    for trunk in trunks:
        gateway = ET.SubElement(gateways, "gateway", name=str(trunk['id']))
        params = {
            'username': trunk.get('username', ''),
            'password': trunk.get('password', ''),
            'from-user': trunk.get('from_user', ''),
            'from-domain': trunk.get('from_domain', ''),
            'proxy': trunk.get('proxy', ''),
            'register': 'true',
            'register-transport': 'udp',
            'expire-seconds': '600',
            'retry-seconds': '30',
            'context': 'incoming-default'
        }
        for key, value in params.items():
            ET.SubElement(gateway, "param", name=key, value=str(value))

    xml_response = ET.tostring(freeswitch_document, encoding='utf-8', method='xml')
    return Response(xml_response, mimetype='text/xml')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)