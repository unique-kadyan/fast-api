from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
from config.settings import settings


DATABASE_URL = settings.DATABASE_URL

engine = create_async_engine(DATABASE_URL, echo=True, pool_pre_ping=True)
SessionLocal = sessionmaker(
    autocommit=False,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
    bind=engine,
)

Base = declarative_base()


async def init_db():
    async with SessionLocal() as db:
        try:
            yield db
        except Exception as e:
            print(f"Database connection error: {e}")
        finally:
            await db.close()
