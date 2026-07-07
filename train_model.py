import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import joblib

# Load the dataset
df = pd.read_csv("dataset/spam.csv", encoding="latin-1")

# Keep only the first two columns
df = df[['v1', 'v2']]

# Rename the columns
df.columns = ['label', 'message']

# Display the first five rows
print(df.head())

# Check dataset information
print(df.shape)
print(df.info())

# Convert labels into numbers
df['label'] = df['label'].map({
    'ham': 0,
    'spam': 1
})

print("\nAfter Label Encoding:")
print(df.head())

# Separate the input (features) and output (target)
X = df['message']
y = df['label']

print("\nFeatures (X):")
print(X.head())

print("\nTarget (y):")
print(y.head())

# Create the CountVectorizer object
vectorizer = CountVectorizer()

# Learn the vocabulary and transform the messages into numerical features
X = vectorizer.fit_transform(X)

print("\nShape of transformed data:")
print(X.shape)

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining data shape:", X_train.shape)
print("Testing data shape:", X_test.shape)

print("Training labels:", y_train.shape)
print("Testing labels:", y_test.shape)

# Create the model
model = MultinomialNB()

# Train the model
model.fit(X_train, y_train)

# Predict labels for the test data
y_pred = model.predict(X_test)

print("\n✅ Model training completed successfully!")

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", accuracy)
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Save the trained model
joblib.dump(model, "models/spam_model.pkl")

# Save the CountVectorizer
joblib.dump(vectorizer, "models/vectorizer.pkl")

print("\n✅ Model and Vectorizer saved successfully!")