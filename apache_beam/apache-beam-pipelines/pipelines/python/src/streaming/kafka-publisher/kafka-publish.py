import time
import json
import random
from kafka import KafkaProducer

# Configuration for your local Kafka
bootstrap_servers = ['kafka:9092']
topic_name = 'my-test-topic'

# Create a Kafka producer
producer = KafkaProducer(
    bootstrap_servers=bootstrap_servers,
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

# Function to generate sample data
def generate_data():
    while True:
        data = {
            'event_time': time.time(),
            'user_id': random.randint(1, 1000),
            'action': random.choice(['click', 'view', 'purchase']),
            'page_id': random.randint(1, 50)
        }
        print(f"Producing message: {data}")
        producer.send(topic_name, value=data)
        time.sleep(1) # Send a message every second

if __name__ == "__main__":
    generate_data()
