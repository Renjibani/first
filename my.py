from fastapi import FastAPI
app=FastAPI()
@app.get("/")
def root():
    return {"message":"湖南第一师范学院"}
@app.get("/add/{a}/{b}")
def add(a:int,b:int):
    result =a+b
    return {"a ":a,"b":b,"sum":result}