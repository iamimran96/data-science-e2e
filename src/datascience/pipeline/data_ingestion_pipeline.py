from src.datascience.config.configuration import ConfigurationManager
from src.datascience.components.data_ingestion import DataIngestion
from src.datascience import logger

# DATA INGESTION STAGE
class DataIngestionTrainingPipeline:
    def __init__(self):
        pass

    def data_ingestion(self):
        config=ConfigurationManager()
        data_ingestion_config=config.get_data_ingestion_config()
        data_ingestion=DataIngestion(config=data_ingestion_config)
        data_ingestion.download_data()
        data_ingestion.extract_zip_file()


if __name__=="__main__":
    try:
        logger.info(f"{'>>'*20} Data Ingestion {'<<'*20}")
        obj=DataIngestionTrainingPipeline()
        obj.data_ingestion()
        logger.info(f"{'>>'*20} Completed {'<<'*20} \n\n")
    except Exception as e:
        logger.exception(e)