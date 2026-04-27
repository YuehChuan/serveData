# -*- coding: utf-8 -*-
import requests
import os
import base64
import csv

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

folderPath = os.path.join(BASE_DIR, "data/sample")
folderPath1 = os.path.join(BASE_DIR, "data/sample")
trendPath = os.path.join(BASE_DIR, "data/trend")


def png_to_base64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")  # ✅ FIXED

def packingImgs(folderPath):
    files = os.listdir(folderPath)
    filenameList = []
    base64ImgList = []

    for file in files:
        if file.endswith(".png"):
            filenameList.append(int(os.path.splitext(file)[0]))

    filenameList.sort()

    for file in filenameList:
        path = f"{folderPath}/{file}.png"
        base64ImgList.append(png_to_base64(path))

    return base64ImgList if len(base64ImgList) >= 1 else False


def packingTrend(path):
    mv, pps = [], []

    with open(path) as csvfile:
        rows = csv.reader(csvfile)
        next(rows)

        for row in rows:
            mv.append(float(row[0]))
            pps.append(float(row[1]))

    return [list(x) for x in zip(mv, pps)]


def packet_factory(ch, folderPath, trendFile):
    return {
        "ch": ch,
        "PRPDArrays": packingImgs(folderPath),
        "TrendArray": packingTrend(trendFile)
    }


obj = {
    "length": 3,
    "JSONAiInputs": [
        packet_factory(1, folderPath, trendPath+'/trend1.csv'),
        packet_factory(3, folderPath1, trendPath+'/trend3.csv')
    ]
}

response = requests.post(
    url='http://127.0.0.1:9997/Analysis/By/PT',  # ✅ FIX endpoint
    json=obj
)

print(response.status_code)
print(response.json())
