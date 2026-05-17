import pika
import sys

binding_key = sys.argv[1] if len(sys.argv) > 1 else '#'

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

exchange_name = 'game_events'
channel.exchange_declare(exchange=exchange_name, exchange_type='topic')

result = channel.queue_declare(queue='', exclusive=True)
queue_name = result.method.queue

channel.queue_bind(exchange=exchange_name, queue=queue_name, routing_key=binding_key)

print(f" [*] Announcer is live! Listening for [{binding_key}] events...")

def callback(ch, method, properties, body):
    message = body.decode()
    routing_key = method.routing_key
    print(f" [🔊] ANNOUNCER SHOUTS: {message} (Caught via: {routing_key})")

channel.basic_consume(queue=queue_name, on_message_callback=callback, auto_ack=True)

try:
    channel.start_consuming()
except KeyboardInterrupt:
    print("\n [x] Announcer turned off.")