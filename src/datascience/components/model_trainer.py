
import os
import pandas as pd
from sklearn.linear_model import ElasticNet
import joblib
from src.datascience.entity.config_entity import ModalTrainingConfig
from src.datascience import logger

# MODEL TRAINER CONFIG
class ModelTrainer:
    def __init__(self, config: ModalTrainingConfig):
        self.config = config

    def train(self):
        train = pd.read_csv(self.config.train_data_path)
        test = pd.read_csv(self.config.test_data_path)

        train_x = train.drop(columns=[self.config.target_column], axis=1)
        train_y = train[self.config.target_column]
        test_x = test.drop(columns=[self.config.target_column], axis=1)
        test_y = test[self.config.target_column]

        lr = ElasticNet(
            alpha=self.config.alpha,
            l1_ratio=self.config.l1_ratio,
            random_state=42
        )

        lr.fit(train_x, train_y)

        joblib.dump(lr, os.path.join(self.config.root_dir, self.config.model_name))
