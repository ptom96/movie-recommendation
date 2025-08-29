# Movie Recommender Capstone Project

## Overview
This project provides **movie recommendations** based on user input using **content-based filtering** techniques. The recommendation engine leverages movie metadata such as genres, titles, and other relevant attributes to suggest similar movies.

---

## Data Used
- **Dataset:** [Kaggle Movie Dataset](https://www.kaggle.com/datasets)  
- **Content:** Movie titles, genres, and additional metadata  
- **Location:** Stored in the `data/` folder of the project  

---

## Folder Structure

```
movie_recommender_capstone/
│── app.py                 # Entry point; initializes Flask app
│── routes.py              # Defines API endpoints (upload, recommend, etc.)
│── data_processing.py     # Data loading, cleaning, and preprocessing functions
│── recommendation.py      # Content-based recommendation logic using similarity metrics
│── models/                # Stores trained models and pickled similarity matrix
│── requirements.txt       # Python dependencies
│── README.md              # Project documentation
│── data/                  # CSV dataset
```

---

## Installation

### 1. Python Dependencies
Install required Python libraries:

```bash
pip install -r requirements.txt
```

### 2. Postman Extension (for API testing)
1. Open VS Code and navigate to the **Extensions** pane  
2. Search for **Postman** and install the extension  
3. Log in or create a Postman account to activate the extension  
4. After installation, Postman will appear as a panel in VS Code

---

## Running the Application

1. Open VS Code and set the workspace to `movie_recommender_capstone`  
2. Open a new terminal and run the Flask app:

```bash
python app.py
```

3. Open the **Postman extension** and create a **New HTTP Request**  
4. Set the request method to `GET`  
5. Enter the following URL format and send the request:

```
http://127.0.0.1:5000/recommend?title=<MovieTitle>&n=<NumberOfRecommendations>
```

**Example:**

```
http://127.0.0.1:5000/recommend?title=Jumanji&n=5
```

> Replace `Jumanji` with other movie titles like `Toy Story`, `Grumpier Old Men`, `Waiting to Exhale`, or `Father of the Bride Part II` to test additional cases.

---

## API Response Example

```json
{
  "favoriteMovie": "Jumanji",
  "recommendations": [
    "Indian in the Cupboard, The",
    "NeverEnding Story III, The",
    "Escape to Witch Mountain",
    "Darby O'Gill and the Little People",
    "Return to Oz"
  ]
}
```

---

## Recommendation Logic
- **Content-Based Filtering:**  
  - Uses **TF-IDF vectorization** on movie metadata (genres, titles)  
  - Computes **cosine similarity** between movies  
  - Returns top-N similar movies to the user-provided input  

---


