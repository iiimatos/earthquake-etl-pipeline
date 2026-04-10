from app.api_client import fetch_earthquakes
from app.database import SessionLocal
from app.services.earthquake_service import transform_data, save_earthquakes
from app.models import Base
from app.database import engine
from app.utils.logger import logger


def run():
    logger.info("Iniciando pipeline")
    
    raw_data = fetch_earthquakes()
    transformed = transform_data(raw_data)

    session = SessionLocal()
    save_earthquakes(session, transformed)
    session.close()

    logger.info("Pipeline finalizado")

if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    run()