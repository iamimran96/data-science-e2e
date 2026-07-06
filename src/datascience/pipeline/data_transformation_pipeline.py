from src.datascience.config.configuration import ConfigurationManager
from src.datascience.components.data_transformation import DataTransformation
from src.datascience import logger


# DATA TRANSFORMATION STAGE
class DataTransformationTrainingPipeline:
    def __init__(self):
        pass

    def data_transformation(self):
        config = ConfigurationManager()
        data_transformation_config = config.get_data_transformation_config()
        data_transformation = DataTransformation(config=data_transformation_config)
        data_transformation.train_test_spliting()


if __name__ == "__main__":
    try:
        logger.info(f"{'>>'*20} Data Transformation {'<<'*20}")
        obj = DataTransformationTrainingPipeline()
        obj.data_transformation()
        logger.info(f"{'>>'*20} Completed {'<<'*20} \n\n")
    except Exception as e:
        logger.exception(e)
        raise e