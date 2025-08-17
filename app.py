# app.py
from flask import Flask, render_template, request
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from scipy.cluster.hierarchy import linkage, fcluster

app = Flask(__name__)

# Load model and vectorizer
vectorizer, Z = pickle.load(open('hierarchical_model.pkl', 'rb'))

# Number of clusters
NUM_CLUSTERS = 5

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        doc = request.form["document"]
        doc_vector = vectorizer.transform([doc])
        
        # Predict cluster
        cluster_label = fcluster(Z, t=NUM_CLUSTERS, criterion='maxclust')[0]
        
        cluster_names = {
            1: "Technology",
            2: "Sports",
            3: "Politics",
            4: "Entertainment",
            5: "Science"
        }
        
        cluster_name = cluster_names.get(cluster_label, f"Cluster {cluster_label}")
        
        return render_template("index.html", cluster=cluster_name, document=doc)
    
    return render_template("index.html", cluster=None)

if __name__ == "__main__":
    app.run(debug=True)
