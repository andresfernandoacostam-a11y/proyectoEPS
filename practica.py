import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score


datos = pd.read_csv("http://archive.ics.uci.edu/static/public/186/data.csv")

print(datos.head())

subconjunto = datos[datos['quality'].isin([5,7])]


X = subconjunto.iloc[:,0:1]
y = subconjunto['quality']

X_train,X_test,y_train,y_test = train_test_split(
    X,y,_test_size=0.3,random_state=42
)


print(subconjunto)

clasificacionPH = datos.groupby('quality')['pH'].agg('max')

print(clasificacionPH)

mlp = MLPClassifier(
    hidden_layer_sizes=(10,10),
    random_state=42,
    activation='logistic',
    max_iter=1000
)
mlp.fit(X_train, y_train)

score = mlp.score(X_test, y_test) 

print(score)

vino=[[7.9,0.6,0.06,1.6,0.069,15,59,0.9964,3.3,0.46,0.7],
[8.9,0.8,0.1,1.6,0.07,17,65,0.1,3.4,0.5,0.8],
[7.3,0.65,0,1.2,0.065,15,21,0.9946,3.39,0.47,10]]

y_pred = mlp.predict(vino)

print(y_pred)

