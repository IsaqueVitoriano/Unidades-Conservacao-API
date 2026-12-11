from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase

from config.config import get_settings

settings = get_settings()


class Database:
    client: AsyncIOMotorClient | None = None
    db: AsyncIOMotorDatabase | None = None


db_connection = Database()


async def connect_mongo_db() -> None:
    try:
        db_connection.client = AsyncIOMotorClient(
            settings.MONGO_URI,
            minPoolSize=settings.MONGO_MIN_POOL_SIZE,
            maxPoolSize=settings.MONGO_MAX_POOL_SIZE,
            serverSelectionTimeoutMS=settings.MONGO_TIMEOUT_MS,
        )

        db_connection.db = db_connection.client[settings.MONGO_DB_NAME]

        await db_connection.client.admin.command("ping")
        print(f"Testando conexão com o banco MongoDB: {settings.MONGO_DB_NAME}")
    except Exception as e:
        print(f"Erro ao estabelecer conexão: {e}")
        raise


async def close_mongo_db():
    if db_connection.client is not None:
        db_connection.client.close()

        db_connection.client = None
        db_connection.db = None

        print("Conexão com MongoDB fechada")


def get_database() -> AsyncIOMotorDatabase:
    if db_connection.db is None:
        raise RuntimeError("Banco de dados não inicializado")
    return db_connection.db
