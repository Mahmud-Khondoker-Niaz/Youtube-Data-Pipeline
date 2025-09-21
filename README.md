
# YouTube Video Data Pipeline & ML Classification Project

## Project Overview
This project demonstrates an end-to-end **ETL pipeline** and **Machine Learning model** for analyzing YouTube video data.  
The pipeline extracts, transforms, and loads data from CSV files into PostgreSQL, and the ML model predicts whether a video will be **highly popular** or not based on features like likes, comments, tags, and publish date.

---

## Tech Stack
- **Python 3.10+**  
- **Pandas** (data manipulation)  
- **scikit-learn** (ML classification)  
- **PostgreSQL** (database)  
- **SQLAlchemy** (Python-DB integration)  

---

## Project Structure
```

youtube-data-pipeline/
│
├── main.py                 # ETL pipeline
├── ml\_pipeline.py          # ML pipeline (classification)
├── src/                    # modular functions: extract.py, transform.py, load.py
├── data/
│   ├── USvideos.csv        # input data
│   └── USvideos\_with\_predictions.csv   # ML predictions output
├── logs/                   # pipeline logs
├── requirements.txt
├── README.md
└── .env

````

---

## How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
````

### 2. Run ETL pipeline

```bash
python main.py
```

* Extracts data from `data/USvideos.csv`
* Cleans and transforms data
* Loads cleaned data into PostgreSQL (`youtube_videos` table)

### 3. Run ML pipeline

```bash
python ml_pipeline.py
```

* Uses ETL data to create features
* Trains a Random Forest classifier to predict **high/low popularity**
* Saves predictions to:

  * CSV: `data/USvideos_with_predictions.csv`
  * PostgreSQL table: `youtube_videos_pred`

---

## Features & Highlights

* **Automated ETL pipeline:** data extraction → cleaning → database load
* **ML classification:** predicts video popularity (high/low)
* **Database integration:** PostgreSQL support via SQLAlchemy
* **CSV output:** easy to share and visualize
* **High accuracy:** Random Forest model achieves \~98% accuracy

---

## Optional Visualizations

* Top predicted popular videos
* Feature importance chart
* Views distribution by popularity label

---

## Author

**Khondoker Niaz Mahmud**

* MSc Artificial Intelligence Student, BTU Cottbus
* GitHub: [Profile](https://github.com/Mahmud-Khondoker-Niaz)

