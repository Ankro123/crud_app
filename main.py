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
def read_item(item_id: int):
    try:
        with open(filename, 'r') as file:
            csvReader = csv.DictReader(file, fields)
            for row in csvReader:
                if row['id'] == str(item_id):
                    return row
            else:
                return 'Item not found'
    except FileNotFoundError:
        with open(filename, 'w'):
            return 'Item not found' 

@app.post('/items/add_item')
def update_item(item:Item):
    data = []
    header_skip = False
    try:
        with open(filename, 'r', newline='') as file:
            csvReader = csv.DictReader(file, fields)
            for row in csvReader:
                if not header_skip:
                    header_skip = True
                    continue
                
                if str(item.id) == row['id']:
                    return 'No duplicate IDs allowed'
                
                data.append(row)
    except FileNotFoundError:
        with open(filename, 'w') as file:
            pass
    except Exception as e:
        return {'message': e}
    
        
    data.append({'id':item.id, 'name':item.name, 'qty': item.qty})
    
    with open(filename, 'w', newline='') as file:
        csvWriter = csv.DictWriter(file, fields)
        csvWriter.writeheader()
        csvWriter.writerows(data)
        
    return data
