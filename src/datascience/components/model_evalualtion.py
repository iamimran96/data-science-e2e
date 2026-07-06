import os
import mlflow
import mlflow.sklearn
import numpy as np
import joblib
from pathlib import Path
import pandas as pd
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from urllib.parse import urlparse
from src.datascience.utils.common import save_json
from src.datascience.entity.config_entity import ModelEvaluationConfig


os.environ["MLFLOW_TRACKING_URI"]="https://dagshub.com/iamimransaeed1996338/datascienceproject.mlflow"
os.environ["MLFLOW_TRACKING_USERNAME"]="iamimransaeed1996338"
os.environ["MLFLOW_TRACKING_PASSWORD"]="aefa2de9b23d0cc61136f1319169aa5b28b5359f"

# MODEL EVALUATION CONFIG
class ModelEvaluation:
    def __init__(self, config: ModelEvaluationConfig):
        self.config = config

    def evaluate_model(self, real, pred):
        rmse = np.sqrt(mean_squared_error(real, pred))
        mae = mean_absolute_error(real, pred)
        r2 = r2_score(real, pred)
        return rmse, mae, r2

    def log_into_mlflow(self):
        test_data = pd.read_csv(self.config.test_data_path)
        model = joblib.load(self.config.model_path)

        test_x = test_data.drop(columns=[self.config.target_column], axis=1)
        test_y = test_data[[self.config.target_column]]

        mlflow.set_tracking_uri(self.config.mlflow_uri)

        tracking_url_type_store = urlparse(
            mlflow.get_tracking_uri()
        ).scheme

        with mlflow.start_run():
            predicted_qualities = model.predict(test_x)

            (rmse, mae, r2) = self.evaluate_model(
                real=test_y, pred=predicted_qualities
            )

            scores = {"rmse": rmse, "mae": mae, "r2": r2}

            save_json(
                path=Path(self.config.metric_file_name),
                data=scores,
            )

            mlflow.log_params(self.config.all_params)

            mlflow.log_metric("rmse", rmse)
            mlflow.log_metric("r2", r2)
            mlflow.log_metric("mae", mae)

            if tracking_url_type_store != "file":
                mlflow.sklearn.log_model(model, "model", registered_model_name="ElasticnetModel")
            else:
                mlflow.sklearn.log_model(model, "model")
    