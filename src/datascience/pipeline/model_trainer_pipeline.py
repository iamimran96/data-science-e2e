from src.datascience.components.model_trainer import ModelTrainer
from src.datascience.config.configuration import ConfigurationManager
from src.datascience import logger

# MODEL TRAINER STAGE
class ModelTrainerTrainingPipeline:
    def __init__(self):
        pass

    def model_trainer(self):
        config = ConfigurationManager()
        model_trainer_config = config.get_model_training_config()
        model_trainer = ModelTrainer(config=model_trainer_config)
        model_trainer.train()

if __name__ == "__main__":
    try:
        logger.info(f"{'>>'*20} Model Trainer {'<<'*20}")
        obj = ModelTrainerTrainingPipeline()
        obj.model_trainer()
        logger.info(f"{'>>'*20} Completed {'<<'*20} \n\n")
    except Exception as e:
        logger.exception(e)
        raise e