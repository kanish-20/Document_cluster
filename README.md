# Document/Text Clustering Project
## Overview

This project demonstrates document clustering using the Hierarchical Clustering algorithm. The system groups similar text documents together without prior labels, allowing you to identify patterns or topics in a collection of text data.

## Features

- Input a text document and find the cluster it belongs to.

- Groups similar documents based on content similarity.

 -Provides an unsupervised approach to organize and analyze text data.

- Easy-to-use web interface with HTML and CSS input form.

## Dataset

- A collection of text documents on various topics like Technology, Sports, Politics, Entertainment, Science.

- The dataset is used to train the clustering model.

- Format: .csv or .txt, with one document per row.

## Algorithm

**Hierarchical Clustering (Agglomerative):**

- Measures similarity between documents using TF-IDF vectors.

- Merges the closest clusters iteratively to form a hierarchy.

- Produces a dendrogram representing clusters at various levels.

- Suitable for discovering natural groupings in text data.

## Project Folder
```
document_clustering_project/
│
├── train_model.py          # Script to train the Hierarchical Clustering model
├── app.py                  # Flask web application for document input & cluster prediction
├── requirements.txt        # Python dependencies
├── document_dataset.txt    # Sample dataset (documents in notepad format)
├── document_clusters.pkl   # Saved model after training
│
├── templates/
│   └── index.html          # HTML page for user input and display results
│
└── static/
    └── style.css           # CSS for styling the web interface
```

## Dependencies

- Python 3.x

- Flask

- scikit-learn

- pandas

- numpy

## Installation

### 1.Clone the repository:
```
git clone <repo_link>
cd document_clustering
```

### 2.Install dependencies:
```
pip install -r requirements.txt
```

### 3.Train the model:
```
python train_model.py
```

### 4.Run the web app:
```
python app.py
```

### Open the browser:
```
http://127.0.0.1:5000
```

## Screenshots

![WhatsApp Image 2025-08-17 at 12 59 17](https://github.com/user-attachments/assets/c199174d-e62f-4dca-9915-e3cf15a6a194)

![WhatsApp Image 2025-08-17 at 12 59 17 (1)](https://github.com/user-attachments/assets/f03e2821-0e96-4bb3-a7b7-f4502932222d)

![WhatsApp Image 2025-08-17 at 12 59 17 (2)](https://github.com/user-attachments/assets/b1589f4f-ba8e-40ae-bf5f-3dc5670706a1)


