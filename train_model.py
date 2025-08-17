# train_model.py
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from scipy.cluster.hierarchy import linkage, fcluster
import pickle

# Load dataset
with open('topic_dataset.csv', 'r') as file:
    documents = file.readlines()

# Remove trailing newline characters
documents = [doc.strip() for doc in documents]

# Vectorize text using TF-IDF
vectorizer = TfidfVectorizer(stop_words='english')
X = vectorizer.fit_transform(documents)

# Hierarchical clustering
Z = linkage(X.toarray(), method='ward')
clusters = fcluster(Z, t=5, criterion='maxclust')  # 5 clusters

# Save model and vectorizer
pickle.dump((vectorizer, Z), open('hierarchical_model.pkl', 'wb'))
pickle.dump(clusters, open('clusters.pkl', 'wb'))

print("Training complete. Model saved.")
