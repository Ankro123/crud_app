from fastapi import FastAPI
from pydantic import BaseModel
import csv

app = FastAPI()

class Item(BaseModel):
    id:int
    name:str
    qty:int

filename = 'items.csv'
fields = ['id', 'name', 'qty']

@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {'item_id': item_id, 'q': q}

@app.put('/items/{item_id}')
def update_item(item:Item):
    data = []
    header_skip = False
    try:
        with open(filename, 'r') as file:
            csvReader = csv.DictReader(file, fields)
            for row in csvReader:
                if not header_skip:
                    header_skip = True
                    continue
                data.append(row)
    except FileNotFoundError:
        with open(filename, 'w') as file:
            pass
    
        
    data.append({'id':item.id, 'name':item.name, 'qty': item.qty})
    
    with open(filename, 'w', newline='', encoding='utf-8') as file:
        csvWriter = csv.DictWriter(file, fields)
        csvWriter.writeheader()
        csvWriter.writerows(data)
        
    return data
