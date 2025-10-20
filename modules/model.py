from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn import svm
from sklearn.metrics import confusion_matrix
import numpy as np
import joblib

"""
y, X = np.hsplit(yX, [1])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)

clf = svm.SVC()
param_grid = {
    'C': [0.1, 1, 10, 100],  
    'gamma': [1, 0.1, 0.01, 0.001],
    'kernel': ['rbf']
}

strat_cv = StratifiedKFold(n_splits=5)
grid = GridSearchCV(clf, param_grid, cv=strat_cv)
grid.fit(X_train, np.ravel(y_train))

for res in grid.cv_results_ :
    print(f"{res}: {grid.cv_results_[res]}\n")

print(grid.best_params_, grid.best_score_)

best_clf = grid.best_estimator_

y_test_pred = best_clf.predict(X_test)
print(confusion_matrix(y_test, y_test_pred))
print("Score:", best_clf.score(X_test, np.ravel(y_test)))

"""

class GestureClassifier():
    def __init__(self, name):
        self.clf = joblib.load(name)
        self.LABELS = ["up", "right", "down", "left", "open", "closed"]

    def predict(self, x): 
        return self.clf.predict(x), self.clf.predict_proba(x)
    
gesture_clf = GestureClassifier("gesture_classifier.pkl")