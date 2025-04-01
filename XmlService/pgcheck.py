
import xml.etree.ElementTree as ET
import psycopg2
import psycopg2.extras
import textwrap

# Параметры подключения к удалённой базе данных
db_config = {
    'host': '45.139.79.154',
    'database': 'default_db',
    'user': 'gen_user',
    'password': ':GWXX~RZ7FN#Kl'
}
connection = psycopg2.connect(**db_config)
cursor = connection.cursor(cursor_factory=psycopg2.extras.DictCursor)
# Извлекаем данные для всех активных транков
cursor.execute("SELECT * FROM freeswitch_schema.sip_trunk WHERE is_active = TRUE")
trunks = cursor.fetchall()
print(trunks)