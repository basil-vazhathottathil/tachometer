from fastapi import FastAPI , WebSocket
import threading , time, json 
from app.obd_sim import obd_reader

app = FastAPI()

#this line creates a background thread that runs the read_loop , daemon makes it stop when api stops
threading.Thread(target=obd_reader.read_loop, daemon=True).start()

@app.get('/rpm')
def get_rpm():
    return {"rpm": obd_reader.rpm}

@app.get('/speed')
def get_speed():
    return {"speed": obd_reader.speed}

@app.websocket("/ws/live")
async def live(ws:WebSocket):
    await ws.accept()
    while True:
        data= {"rpm": obd_reader.rpm,"speed":obd_reader.speed}
        await ws.send_text(json.dumps(data))
        time.sleep(0.2)