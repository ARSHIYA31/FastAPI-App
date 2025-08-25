""" from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel
app = FastAPI()

@app.get('/blog')
# '/' is a path and get is the operation on the path and @app is the path operation function
def index(limit= 10, published: bool = True, sort: Optional[str] = None):
    # only get 10 published blogs
    if published:
        return {'data': f'{limit} published blogs from the db'}
    else:
        return {'data': f'{limit} blogs from the db'}

@app.get('/blog/unpublished')
def unpublished():
    return {'data': 'all unpublished blogs'}

@app.get('/blog/{id}')  # /blog/{id} - dynamic routing
def show(id: int):
    # fetch blog with id = id
    return {'data': id}


#for running the code the cmd will be - uvicorn filename:variable where instance is called (here the cmd would be 'uvicorn main:app') 




@app.get('/blog/{id}/comments')
def comments(id, limit=10):
    #fetch comments of blog with id = id
    return 10
    return {'data':{'1','2'}}



class Blog(BaseModel):  #this is a blog model which is a pydantic model
 title: str
 body: str
 published_at: Optional[bool]



@app.post('/blog')
def create_blog(blog: Blog): #we use this blog model here and get the values from user to api and this function act as a request body.
    return{'data': f"Blog is created with title as {blog.title}"}
    
"""