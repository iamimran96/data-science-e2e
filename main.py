from src.datascience import logger
from src.datascience.pipeline.data_ingestion_pipeline import DataIngestionTrainingPipeline
from src.datascience.pipeline.data_validation_pipeline import DataValidationTrainingPipeline
from src.datascience.pipeline.data_transformation_pipeline import DataTransformationTrainingPipeline
from src.datascience.pipeline.model_trainer_pipeline import ModelTrainerTrainingPipeline
from src.datascience.pipeline.model_evaluation_pipeline import ModelEvaluationTrainingPipeline

STAGE_NAME = "Data Ingestion Stage"

try:
    logger.info(f"{'>>'*20} {STAGE_NAME} {'<<'*20}")
    obj = DataIngestionTrainingPipeline()
    obj.data_ingestion()
    logger.info(f"{'>>'*20} Completed {STAGE_NAME} {'<<'*20} \n\n")
except Exception as e:
    logger.exception(e)
    raise e


STAGE_NAME = "Data Validation Stage"

try:
    logger.info(f"{'>>'*20} {STAGE_NAME} {'<<'*20}")
    obj = DataValidationTrainingPipeline()
    obj.data_validation()
    logger.info(f"{'>>'*20} Completed {STAGE_NAME} {'<<'*20} \n\n")
except Exception as e:
    logger.exception(e)
    raise e

STAGE_NAME = "Data Transformation Stage"

try:
    logger.info(f"{'>>'*20} {STAGE_NAME} {'<<'*20}")
    obj = DataTransformationTrainingPipeline()
    obj.data_transformation()
    logger.info(f"{'>>'*20} Completed {STAGE_NAME} {'<<'*20} \n\n")
except Exception as e:
    logger.exception(e)
    raise e

STAGE_NAME = "Model Trainer Stage"
try:
    logger.info(f"{'>>'*20} {STAGE_NAME} {'<<'*20}")
    obj = ModelTrainerTrainingPipeline()
    obj.model_trainer()
    logger.info(f"{'>>'*20} Completed {STAGE_NAME} {'<<'*20} \n\n")
except Exception as e:
    logger.exception(e)
    raise e

STAGE_NAME = "Model Evaluation Stage"
try:
    logger.info(f"{'>>'*20} {STAGE_NAME} {'<<'*20}")
    obj = ModelEvaluationTrainingPipeline()
    obj.model_evaluation()
    logger.info(f"{'>>'*20} Completed {STAGE_NAME} {'<<'*20} \n\n")
except Exception as e:
    logger.exception(e)
    raise e