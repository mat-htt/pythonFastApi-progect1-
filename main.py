import uvicorn

from routers import router
from typing import Union
from schemas import Person
from fastapi import FastAPI, Query
from typing import List
from database import engine, Base

Base.metadata.create_all(bind=engine)
app = FastAPI()
app.include_router(router, prefix='/car')

@app.get("/")
def read_root():
    return {"Hello": "World2"}


if __name__ == '__main__':
    uvicorn.run("main:app", host='127.0.0.1', port=8080, reload=True)



























