from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import MaxAbsScaler


def make_model(name, seed=42):
    if name == "majority":
        return DummyClassifier(strategy="prior")
    if name == "logistic_l1":
        return make_pipeline(MaxAbsScaler(),
                             LogisticRegression(penalty="l1", solver="liblinear",
                                                class_weight="balanced", random_state=seed))
    if name == "random_forest":
        return RandomForestClassifier(n_estimators=500, class_weight="balanced_subsample",
                                      n_jobs=-1, random_state=seed)
    if name == "xgboost":
        from xgboost import XGBClassifier
        return XGBClassifier(n_estimators=400, max_depth=4, learning_rate=0.05,
                             subsample=0.8, colsample_bytree=0.5, eval_metric="logloss",
                             random_state=seed)
    raise ValueError(name)
