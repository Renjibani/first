from fastapi import FastAPI
app=FastAPI()
@app.get("/square")
def square(num:int):
    return {"original":num,"square":num*num}