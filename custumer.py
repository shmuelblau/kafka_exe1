# consumer_names.py

from kafka import KafkaConsumer

consumer = KafkaConsumer(
    'names-topic',
    bootstrap_servers='localhost:9092',
    auto_offset_reset='earliest',
    group_id='name-filter',
    value_deserializer=lambda v: v.decode('utf-8')
)

print("מאזין להודעות... (A-M בלבד)")
while True:
    for message in consumer:
        name = message.value
        if name[0].upper() >= 'A' and name[0].upper() <= 'M':
            print(f"נתפס: {name}")
