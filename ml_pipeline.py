import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

df = pd.read_csv("data/USvideos.csv")

df["title_length"] = df['title'].apply(len)
df["tag_count"] = df["tags"].apply(lambda x: len(x.split("|")) if pd.notnull(x) else 0)
df["published_day"] = pd.to_datetime(df["publish_time"]).dt.dayofweek
df["likes"] = df["likes"]
df["dislikes"] = df["dislikes"]
df["comment_count"] = df["comment_count"]

# Target column (classification)
threshold = df["views"].quantile(0.8)  # top 20% videos
df["popularity_label"] = df["views"].apply(lambda x: 1 if x >= threshold else 0)

# Quick check
print(df[["title_length", "tag_count", "published_day", "likes", "dislikes", "comment_count", "popularity_label"]].head())



# Features
X = df[["title_length", "tag_count", "published_day", "likes", "dislikes", "comment_count"]]

# Target
y = df["popularity_label"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)


#train_classifier
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

y_pred = clf.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))

# Add predictions to DataFrame
df["predicted_popularity"] = clf.predict(X)

# Save to CSV
df.to_csv("data/USvideos_with_predictions.csv", index=False)

# Optional: save to PostgreSQL
from sqlalchemy import create_engine

# Example PostgreSQL connection
engine = create_engine("postgresql+psycopg2://postgres:123456@localhost:5432/youtube_db")
df.to_sql("youtube_videos_pred", engine, if_exists="replace", index=False)
