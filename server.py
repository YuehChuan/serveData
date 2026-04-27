# -*- coding: utf-8 -*-
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import uvicorn

import base64
import os
from PIL import Image
from io import BytesIO
import csv

app = FastAPI()

# ===== Models =====
class JSONAiInputPT(BaseModel):
    ch: int
    PRPDArrays: List[str]
    TrendArray: List[List]

class JSONAiInputsPT(BaseModel):
    length: int
    JSONAiInputs: List[JSONAiInputPT]


# ===== Config =====
SAVE_ROOT = "./received_data"


# ===== Utils =====
def save_images(ch, images_base64):
    folder = os.path.join(SAVE_ROOT, f"ch_{ch}")
    os.makedirs(folder, exist_ok=True)

    for idx, s in enumerate(images_base64):
        img_bytes = base64.b64decode(s)
        img = Image.open(BytesIO(img_bytes)).convert("RGB")

        save_path = os.path.join(folder, f"{idx}.png")
        img.save(save_path)


def save_trend(ch, trend_array):
    folder = os.path.join(SAVE_ROOT, f"ch_{ch}")
    os.makedirs(folder, exist_ok=True)

    csv_path = os.path.join(folder, "trend.csv")

    with open(csv_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["mv", "pps"])  # header

        for row in trend_array:
            writer.writerow(row)


# ===== API =====
@app.post("/Analysis/By/PT")
async def receive_and_save(data: JSONAiInputsPT):

    for item in data.JSONAiInputs:
        a = item.dict()

        ch = a["ch"]
        images = a["PRPDArrays"]
        trend = a["TrendArray"]

        # ✅ save image + trend
        save_images(ch, images)
        save_trend(ch, trend)

    return {"status": "saved"}


# ===== Run =====
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=9997, reload=True)
