# file: orders/api/api.py
from datetime import datetime
from ORDERS.app import app, get_db_cursor
from starlette import status
from uuid import UUID # universally unique identifier
from starlette.responses import Response
from http import HTTPStatus
# from ORDERS.API.schemas import CreateOrderSchema, GetOrdersSchema, GetOrderSchema
import uuid
from fastapi import HTTPException
from fastapi import Request
from typing import Dict 

# Post-API for sending order to a server
# API CONSISTS OF AN END POINT AND NAME IT ACCORDING CONVENTION
# async execution of a function doesnot depend on any other function
# Params and Patload
# Params url of the string,payload body of the url
@app.post('/orders')
async def create_order(request: Request):
    
    data = await request.json()
    print(data)
    id = str(uuid.uuid4())
    created_at = datetime.now()
    status = 'created'
    connection,cursor = get_db_cursor()
    try:
        cursor.execute("""
          insert into orders(id,created,status)values (%s,%s,%s);
        """,(id,created_at,status))
        for item in data['order']:
            product = item['product']
            size = item['size']
            quantity = item['quantity']
            cursor.execute("""
               insert into order_items(product,orderid,size,quantity)values(%s,%s,%s,%s)            
            """,(product,id,size,quantity))
        connection.commit()
        return {
            "message": "Order has been successfully created!!",
            "id":id,
            "status": status,
            "created_at": created_at
        }

    except Exception as e:
        print(f'There was an error inserting the data into the db {e}')
        raise HTTPException(status_code = 500, detail = 'FAiled to insert data in the db')

@app.get('/orders')
async def getOrders():    
    connection, cursor = get_db_cursor()
    try:
        # Fetch all the orders from db
        cursor.execute(
            """
            select * from orders
        """
        )
        orders = cursor.fetchall()
        print(orders)
        if not orders:
            raise HTTPException(status_code=404, detail='No orders found')

        result = []

        for order in orders:
            # Fetch all the order items
            cursor.execute("select * from order_items where orderid = %s",(order['id'],))
            order_items = cursor.fetchall()
            print(order_items)
            # Construct the response data for each order
            order_data = {
                'id': order['id'],
                'created': order['created'],
                'status': order['status'],
                'order': [
                    {
                        'product': item['product'],
                        'size':item['size'],
                        'quantity': item['quantity']
                    }
                    for item in order_items
                ]
            }
            result.append(order_data)
        return result 
    except Exception as e:
        print(f'There was an error in fetching the order {e}')
        
        raise HTTPException(status_code=500, detail='Failed to fetch orders from db')
# Fetching a information based on a particular order id
# Passing the information through the params
# Dynamically
@app.get('/orders/{orderid}')
async def getOrderOnId(orderid: str):
    # 
    connection, cursor = get_db_cursor()
    # 
    try:
        cursor.execute("""
        select * from orders where id = %s
    """, (orderid, ))
        order = cursor.fetchone()
        # Gives you result in the form of dictionery
        print(order)
        # Fetch the items related to the order
        cursor.execute("""
        select * from order_items where orderid = %s
        """, (orderid, ))
        order_items = cursor.fetchall()
        # Give the return response
        order_data = {
            'id': order['id'],
            'created': order['created'],
            'status': order['status'],
            # Sending the order_items along with id, created, status
            'order_items': [
                {
                    'item': item['product'],
                    'size': item['size'],
                    'quantity': item['quantity']
                }
                for item in order_items
            ]
        }
        return order_data
    except Exception as e:
        print(f'There was an error in fetching the order {e}')
        raise HTTPException(status_code=500, detail='Failed to fetch order details from db')