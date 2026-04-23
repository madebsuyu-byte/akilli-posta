from fastapi import FastAPI

app = FastAPI()

boxes = {}

@app.post("/box/unlock/{box_id}")
def unlock_box(box_id: str):
    boxes[box_id] = True
    return {"mesaj": "Kilit açma talebi alındı"}

@app.get("/box/status/{box_id}")
def get_status(box_id: str):
    should_unlock = boxes.get(box_id, False)
    if should_unlock:
        boxes[box_id] = False
    return {"should_unlock": should_unlock}