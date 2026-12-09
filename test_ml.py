import pytest
import os
import numpy as np
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import fbeta_score, precision_score, recall_score
from ml.model import load_model, compute_model_metrics


@pytest.fixture
def test_model():
    """
    Use saved pickle model to test functions.
    """
    # Get model path
    project_path = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(project_path, "model", "model.pkl")

    model = load_model(model_path)

    return model


def test_load_model_returns(test_model):
    """
    Test to see if load_model() returns something from the correct model path.
    """
    assert test_model is not None, "Pickle model was not loaded."


def test_saved_model_GBC(test_model):
    """
    Test if saved model is a Gradient Boosting Classifier.
    """
    assert isinstance(test_model, GradientBoostingClassifier), "Saved model is not a Gradient Boosting Classifier"


def test_compute_model_metrics():
    """
    Test if the compute_model_metrics() function return the expected value.
    """
    dum_y = np.array([1, 0, 1, 0, 1, 0, 1])
    dum_pred = np.array([1, 1, 1, 1, 0, 0, 0])

    precision = precision_score(dum_y, dum_pred, zero_division=1)
    recall = recall_score(dum_y, dum_pred, zero_division=1)
    fbeta = fbeta_score(dum_y, dum_pred, beta=1, zero_division=1)

    assert compute_model_metrics(dum_y, dum_pred) == pytest.approx((precision, recall, fbeta)), (
        "The computed metrics are not returning the expected results"
    )
