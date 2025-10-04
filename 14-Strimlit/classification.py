import streamlit as st
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

@st.cache_data
def load_data():
    iris = load_iris()
    df = pd.DataFrame(iris.data, columns=iris.feature_names)
    df['species'] = iris.target
    return df,iris.target_names

df, target_names = load_data()

st.title('Iris Flower Species Prediction')

model = RandomForestClassifier()
model.fit(df.iloc[:,:-1], df['species'])

st.sidebar.header('User Input Parameters')

sepal_length = st.sidebar.slider('Sepal length', 1.0, 10.0, 5.0)
sepal_width = st.sidebar.slider('Sepal width', 1.0, 10.0, 5.0)  
petal_length = st.sidebar.slider('Petal length', 1.0, 10.0, 5.0)
petal_width = st.sidebar.slider('Petal width', 1.0, 10.0, 5.0) 

user_input = pd.DataFrame({
    'sepal length (cm)': [sepal_length],
    'sepal width (cm)': [sepal_width],
    'petal length (cm)': [petal_length],
    'petal width (cm)': [petal_width]
})

prediction = model.predict(user_input)
pridicted_species = target_names[prediction[0]]

st.subheader('Prediction')
st.write(pridicted_species)