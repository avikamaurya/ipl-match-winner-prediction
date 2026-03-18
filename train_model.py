import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

from eda.feature_engineering import create_features

matches = pd.read_csv("ipl_matches.csv")
players = pd.read_csv("players.csv")

dataset = create_features(matches,players)

X = dataset.drop("result",axis=1)
y = dataset["result"]

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2)

model = RandomForestClassifier(n_estimators=200)

model.fit(X_train,y_train)

pred = model.predict(X_test)

accuracy = accuracy_score(y_test,pred)

print("Model Accuracy:",accuracy)

joblib.dump(model,"ipl_model.pkl")