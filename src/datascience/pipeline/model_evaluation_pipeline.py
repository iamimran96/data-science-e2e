from src.datascience.components.model_evalualtion import ModelEvaluation
from src.datascience.config.configuration import ConfigurationManager
from src.datascience import logger

class ModelEvaluationTrainingPipeline:
    def __init__(self):
        pass

    def model_evaluation(self):
        config = ConfigurationManager()
        model_evaluation_config = config.get_model_evaluation_config()
        model_evaluation = ModelEvaluation(config=model_evaluation_config)
        model_evaluation.log_into_mlflow()
    

if __name__ == "__main__":
    try:
        logger.info(f"{'>>'*20} Model Evaluation {'<<'*20}")
        obj = ModelEvaluationTrainingPipeline()
        obj.model_evaluation()
        logger.info(f"{'>>'*20} Completed {'<<'*20} \n\n")
    except Exception as e:
        logger.exception(e)
        raise e