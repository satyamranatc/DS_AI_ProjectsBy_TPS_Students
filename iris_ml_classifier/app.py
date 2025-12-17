import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# Page Config
st.set_page_config(page_title="Iris ML Classifier", page_icon="🌸", layout="wide")

# Custom CSS for beauty
st.markdown("""
<style>
    .main-header {font-size: 2.5rem; color: #4B0082; text-align: center;}
    .sidebar-text {font-size: 1.1rem;}
    .stButton>button {background-color: #4B0082; color: white;}
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-header">🌸 Iris Flower Classification</p>', unsafe_allow_html=True)
st.write("Explore different Machine Learning models to classify Iris flowers based on their sepal and petal measurements.")

# Sidebar
st.sidebar.header("Model Configuration")
model_name = st.sidebar.selectbox("Select Classifier", ("Logistic Regression", "KNN", "SVM", "Decision Tree"))

split_size = st.sidebar.slider("Data Split Ratio (Training %)", 10, 90, 80, 5)

# Load Data
iris = datasets.load_iris()
X = iris.data
y = iris.target
class_names = iris.target_names

# Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=(100-split_size)/100, random_state=42)

st.sidebar.subheader("Hyperparameters")

model = None
params = {}

if model_name == "Logistic Regression":
    C = st.sidebar.number_input("C (Regularization)", 0.01, 10.0, 1.0)
    model = LogisticRegression(C=C, max_iter=1000)
    params['C'] = C
elif model_name == "KNN":
    k = st.sidebar.slider("Number of Neighbors (K)", 1, 15, 3)
    model = KNeighborsClassifier(n_neighbors=k)
    params['K'] = k
elif model_name == "SVM":
    C = st.sidebar.number_input("C (Regularization)", 0.01, 10.0, 1.0)
    kernel = st.sidebar.radio("Kernel", ("rbf", "linear"))
    model = SVC(C=C, kernel=kernel)
    params['C'] = C
    params['Kernel'] = kernel
else:
    max_depth = st.sidebar.slider("Max Depth", 2, 15, 5)
    model = DecisionTreeClassifier(max_depth=max_depth)
    params['Max Depth'] = max_depth

# Run Model
if st.sidebar.button("Classify", type="primary"):
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    
    st.success(f"Model: **{model_name}** | Accuracy: **{acc:.4f}**")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Confusion Matrix")
        fig, ax = plt.subplots()
        cm = confusion_matrix(y_test, y_pred)
        sns.heatmap(cm, annot=True, fmt="d", cmap="Purples", xticklabels=class_names, yticklabels=class_names)
        plt.ylabel("Actual")
        plt.xlabel("Predicted")
        st.pyplot(fig)
        
    with col2:
        st.subheader("Dataset Preview")
        df = pd.DataFrame(X, columns=iris.feature_names)
        df['target'] = y
        df['species'] = df['target'].map(lambda x: class_names[x])
        st.dataframe(df.head(10))

    st.subheader("Model Parameters")
    st.json(params)
else:
    st.info("Adjust parameters in the sidebar and click 'Classify' to see results.")
