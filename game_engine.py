from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel
import pika

app = FastAPI(title="League of Legends Event Router API")

class GameEvent(BaseModel):
    routing_key: str
    message: str

def publish_to_rabbitmq(routing_key: str, message: str):
    connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
    channel = connection.channel()
    
    exchange_name = 'game_events'
    channel.exchange_declare(exchange=exchange_name, exchange_type='topic')
    
    channel.basic_publish(
        exchange=exchange_name,
        routing_key=routing_key,
        body=message
    )
    connection.close()

@app.post("/fire-event")
async def fire_event(event: GameEvent, background_tasks: BackgroundTasks):
    background_tasks.add_task(publish_to_rabbitmq, event.routing_key, event.message)
    
    return {
        "status": "Success", 
        "details": f"Event '{event.routing_key}' fired onto the Rift in the background!"
    }