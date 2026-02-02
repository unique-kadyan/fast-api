from contextlib import asynccontextmanager

from fastapi import FastAPI

from config.db_config import Base, engine
from controller import product_controller


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(title="First CRUD Application", lifespan=lifespan)
app.include_router(product_controller.router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("Main:app", host="localhost", port=8000, reload=True)