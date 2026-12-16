from fastapi import FastAPI
from pydantic import BaseModel
import file_operations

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
    data = file_operations.get_data(filename, fields)
    
    for row in data:
        if row['id'] == str(item_id):
            return row
    else:
        return 'Item not Found'

@app.post('/items/add_item')
def add_item(item:Item):
    data = file_operations.get_data(filename, fields)

    for row in data:
        if row['id'] == str(item.id):
            return 'Duplicates not allowed'
        
    data.append({'id':item.id, 'name':item.name, 'qty': item.qty})

    file_operations.put_data(filename, fields, data)
    return data

@app.put('/items/{item_id}')
def update_item(item_id:int, item_name:str, item_qty:int):
    data = file_operations.get_data(filename, fields)

    for row in data:
        if row['id'] == str(item_id):
            row['name'] = item_name
            row['qty'] = item_qty
            break
    else:
        return 'Item not Found'

    file_operations.put_data(filename, fields, data)
    return data

@app.delete('/items/{item_id}')
def delete_item(item_id:int):
    data = file_operations.get_data(filename, fields)

    for row in data:
        if row['id'] == str(item_id):
            data.remove(row)
            break
    else:
        return 'Item not found'

    file_operations.put_data(filename, fields, data)
    return data
        