import joblib

class GestureClassifier():
    def __init__(self, source_obj):
        self.clf = source_obj["clf"]
        self.le = source_obj["le"]

    def predict(self, x): 
        prediction = self.le.inverse_transform(self.clf.predict(x))[0]
        
        classes = self.le.inverse_transform(self.clf.classes_)
        probabs = self.clf.predict_proba(x)
        probabs_dict = {str(l):float(probabs[0, k]) for k, l in enumerate(classes)}
        probabs_dict = {"up": probabs_dict["up"], "right": probabs_dict["right"], "down": probabs_dict["down"], 
                        "left": probabs_dict["left"], "open": probabs_dict["open"], "closed": probabs_dict["closed"], "none": probabs_dict["none"]}
        
        return prediction, probabs_dict

gesture_clf = GestureClassifier(joblib.load("gesture_classifier_KNN.pkl"))
