from fastapi import FastAPI, Body
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

#This is used for creating validations and specifying types
class Post(BaseModel):
    name: str
    role:Optional[str] =  None #None is null in python , so this key will be optional and by default it will take None.
    published: bool = True # Now if the user doesn't provide the published field while posting it will take the default.

my_posts = [{"name":"Khwaza Saqlain", "role":"Software Developer","published":False},
            {"name":"Junaid Ansari", "role":"Software Developer","published":True},
            {"name":"Polamoni Sai", "role":"Node js Developer","published":False}]

#this is the root endpoint
@app.get("/")
async def root():
    return {"message":"Hello World"}

#get all posts
@app.get("/posts")
async def posts():
    print("my_posts type : ", type(my_posts))
    return{"posts":my_posts} #fastapi internally converts the data for response to json and sends to the client.

#post a new post
@app.post("/createpost")
async def createpost(payload:Post):
    print(payload)
    my_posts.append(payload) #This will append the new entry to the my_posts list.
    print(type(payload)) #Type is <class 'main.Post'> because it is giving type of the pydantic model, but internally for fast api it will send json only.
    payload_dic = payload.model_dump()
    print(type(payload_dic)) # <class 'dict'> this type is dictionary type.
    payload_dic = payload.model_dump_json()
    print(type(payload_dic)) #type is string
    print("payload_dict : ", payload_dic)
    return {"message": "successfully created posts", "data":payload}
