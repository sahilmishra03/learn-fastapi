from pydantic import BaseModel
from typing import List

from fastapi import FastAPI

app = FastAPI()

class Tea(BaseModel):
    id:int
    name:str
    origin:str

teas:List[Tea] = []

@app.get("/")
async def root():
    return {"message": "Welcome to chai code"}

@app.get("/teas")
async def get_teas():
    return teas

@app.post("/teas")
async def add_tea(tea:Tea):
    teas.append(tea)
    return tea

@app.put("/teas/{id}")
async def update_tea(id:int,tea:Tea):
    for i,t in enumerate(teas):
        if t.id==id:
            teas[i]=tea
            return tea
    return {"error":"Tea not found"}

@app.delete("/teas/{id}")
async def delete_tea(id:int):
    for i,t in enumerate(teas):
        if t.id==id:
            removed_tea=teas.pop(i)
            return removed_tea
    return {"error":"Tea not found"}