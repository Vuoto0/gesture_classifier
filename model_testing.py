from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.neighbors import NeighborhoodComponentsAnalysis, KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn import svm
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay, f1_score
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import csv
import joblib
from sklearn.preprocessing import LabelEncoder

df = pd.read_csv("dataset.csv")
df.columns = ["label", "handedness", "thumb_x", "thumb_y", "index_x", "index_y", "middle_x", "middle_y", "ring_x", "ring_y", "pinkie_x", "pinkie_y"]
df = df.drop(columns=["handedness"])

df_means = df.groupby("label").mean()
df_stds = df.groupby("label").std()

print("means:")
print(df_means)
print("\nstds:")
print(df_stds)

df_means.plot.bar(figsize=(8, 6), title="means")
df_stds.plot.bar(figsize=(8, 6), title="stds")
plt.show()

# -------------------------------------------------------------

y_str = []
X = []
with open("dataset.csv", "r") as dataset :
    reader = csv.reader(dataset)

    for row in reader :
        row = np.array(row)
        np_str_features, np_numeric_features = np.hsplit(row, [1])
        np_numeric_features = np.array(np_numeric_features).astype(float)
        y_str.append(str(np_str_features[0]))
        if not len(X) :
            X = np_numeric_features
        else:
            X = np.vstack((X, np_numeric_features))

le = LabelEncoder()
y = le.fit_transform(y_str)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)

nca = NeighborhoodComponentsAnalysis(random_state=42)
knn = KNeighborsClassifier(n_neighbors=3, algorithm="kd_tree")
pipe = Pipeline([('nca', nca), ('knn', knn)])
pipe.fit(X_train, y_train)

joblib.dump({"clf": pipe, "le": le}, "gesture_classifier_KNN.pkl")

labels = ["up", "right", "down", "left", "open", "closed", "none"]

y_test_str = le.inverse_transform(y_test)
y_test_pred = pipe.predict(X_test)
y_test_pred_str = le.inverse_transform(y_test_pred)

cm = confusion_matrix(y_test_str, y_test_pred_str, labels=labels)
cm_display = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=labels)
cm_display.plot()
plt.rcParams['figure.figsize'] = [8, 6]
plt.show()

print("KNN (K = 3) + NCA")
print("Accuracy score:", pipe.score(X_test, y_test))

f1 = f1_score(y_test_str, y_test_pred_str, average=None, labels=labels)
f1_with_labels = {l:float(f1[k]) for k, l in enumerate(labels)}
print("f1 score:", f1_with_labels)

# -------------------------------------------------------------

clf = svm.SVC(probability=True, class_weight="balanced")

param_grid = {
    'C': [0.1, 1, 10, 100],  
    'gamma': [1, 0.1, 0.01, 0.001],
    'kernel': ['rbf']
}

strat_cv = StratifiedKFold(n_splits=5)
grid = GridSearchCV(clf, param_grid, cv=strat_cv)
grid.fit(X_train, y_train)

best_clf = grid.best_estimator_
joblib.dump({"clf": best_clf, "le": le}, "gesture_classifier_SVM.pkl")

y_test_str = le.inverse_transform(y_test)
y_test_pred = best_clf.predict(X_test)
y_test_pred_str = le.inverse_transform(y_test_pred)

cm = confusion_matrix(y_test_str, y_test_pred_str, labels=labels)
cm_display = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=labels)
cm_display.plot()
plt.rcParams['figure.figsize'] = [8, 6]
plt.show()

print("-----------------------------------------")
print("SVM + SSKF (k = 5):")
print("Accuracy score:", best_clf.score(X_test, y_test))

f1 = f1_score(y_test_str, y_test_pred_str, average=None, labels=labels)
f1_with_labels = {l:float(f1[k]) for k, l in enumerate(labels)}
print("f1 score:", f1_with_labels)
