# producer_names.py

import time
import random
from kafka import KafkaProducer

# שמות לדוגמה
names = [
    "Alice", "Bob", "Charlie", "David", "Eve", "Frank", "Grace",
    "Helen", "Irene", "Jack", "Karen", "Larry", "Mike", "Nancy",
    "Oscar", "Paul", "Quincy", "Rachel", "Steve", "Tom", "Uma",
    "Vera", "Wendy", "Xander", "Yossi", "Zara"
]

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: v.encode('utf-8')
)

while True:
    name = random.choice(names)
    producer.send('names-topic', name)
    print(f"נשלח: {name}")
    producer.flush()
    time.sleep(1)
