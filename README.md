# League of Legends Event Router (FastAPI + RabbitMQ)

A fully decoupled, three-tier microservice architecture demonstrating event-driven routing using RabbitMQ's Topic Exchanges.

## 🏗️ Architecture Overview

1. **Producer (FastAPI):** A web server (`game_engine.py`) that receives HTTP POST requests and uses Background Tasks to asynchronously publish events to a RabbitMQ Topic Exchange without blocking the web response.
2. **Message Broker (RabbitMQ):** Runs locally via Docker, utilizing a `topic` exchange to route messages based on dot-separated routing keys (e.g., `champion.yasuo.respawn`).
3. **Dynamic Consumers:** A CLI-driven worker script (`announcer.py`) that spins up temporary queues bound by user-defined wildcard rules (e.g., `champion.#` or `map.turret.*`).

## 🚀 How to Run Locally

### 1. Start the RabbitMQ Broker
Ensure Docker Desktop is running, then spin up the infrastructure:
`docker-compose up -d`

### 2. Setup the Python Environment
Create your virtual environment and install the required dependencies:
`python -m venv venv`
`pip install -r requirements.txt`

### 3. Start the Microservices
You will need three separate terminal windows (all with the `venv` activated).

**Terminal 1 & 2: Start the Listeners**
Run the dynamic consumers with specific binding keys:
`python announcer.py "champion.#"`      
`python announcer.py "map.turret.*"`    

**Terminal 3: Start the API Server**
`uvicorn game_engine:app --reload`

### 4. Fire Events
Open your browser to the FastAPI interactive docs: `http://localhost:8000/docs`
Use the `/fire-event` endpoint to send a JSON payload like:
{
  "routing_key": "champion.yasuo.respawn",
  "message": "Yasuo has respawned!"
}
Watch the specific terminals light up based on the routing key!

### 5. Teardown
When finished, shut down the broker cleanly:
`docker-compose down`