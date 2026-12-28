
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

from scripts.analysis import make_model


def test_make_model():
    model = make_model()

    assert isinstance(model, Pipeline)
    assert isinstance(model.named_steps["standardscaler"], StandardScaler)
    assert isinstance(model.named_steps["logisticregression"], LogisticRegression)
    assert model.named_steps["logisticregression"].max_iter == 5000
