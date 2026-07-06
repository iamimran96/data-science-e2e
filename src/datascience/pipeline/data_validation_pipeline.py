from src.datascience.components.data_validation import DataValidation
from src.datascience.config.configuration import ConfigurationManager
from src.datascience import logger

# DATA VALIDATION STAGE
class DataValidationTrainingPipeline:
    def __init__(self):
        pass

    def data_validation(self):
        config = ConfigurationManager()
        data_validation_config = config.get_data_validation_config()
        data_validation = DataValidation(config=data_validation_config)
        data_validation.validate_all_columns()

if __name__ == "__main__":
    try:
        logger.info(f"{'>>'*20} Data Validation {'<<'*20}")
        obj = DataValidationTrainingPipeline()
        obj.data_validation()
        logger.info(f"{'>>'*20} Completed {'<<'*20} \n\n")
    except Exception as e:
        logger.exception(e)
        raise e