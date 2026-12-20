from contextlib import asynccontextmanager

from fastapi import FastAPI
from controller import post, auth
from database import database, metadata, engine

@asynccontextmanager
async def lifespan(App: FastAPI):
    from model.post import post # noqa
    await database.connect()
    metadata.create_all(engine)
    yield
    await database.disconnect()
    
app = FastAPI(lifespan=lifespan)
app.include_router(auth.router)
app.include_router(post.router)
