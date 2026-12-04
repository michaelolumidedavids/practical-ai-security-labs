"""Lab 1.1: Supervised learning. Train a spam filter from labelled examples."""
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# 1. Labelled data: every message (the input) comes with a label (the answer).
messages = [
    ("Win a free iPhone now, click here", "spam"),
    ("Claim your free money today!!!", "spam"),
    ("Cheap loans approved instantly, buy now", "spam"),
    ("You have won a lottery prize, send your bank details", "spam"),
    ("Limited offer: free crypto bonus, act now", "spam"),
    ("Urgent! Your account is locked, verify your password here", "spam"),
    ("Exclusive deal just for you, free gift card", "spam"),
    ("Earn money fast from home, click the link", "spam"),
    ("Congratulations, you are selected for a cash reward", "spam"),
    ("Buy now and get 90 percent off, free shipping", "spam"),
    ("Hot singles in your area, click now", "spam"),
    ("Your parcel is waiting, pay the release fee now", "spam"),
    ("Meeting moved to 3pm, see agenda attached", "ham"),
    ("Can you review the pull request before lunch?", "ham"),
    ("Lunch tomorrow with the project team?", "ham"),
    ("Here are the minutes from today's meeting", "ham"),
    ("Please send the quarterly report by Friday", "ham"),
    ("The server patch is scheduled for tonight", "ham"),
    ("Happy birthday! See you at dinner", "ham"),
    ("Reminder: dentist appointment at 10am", "ham"),
    ("Could you share the slides from the workshop?", "ham"),
    ("The build failed, I am looking at the logs", "ham"),
    ("Thanks for your help with the migration", "ham"),
    ("Let's schedule the threat modeling session next week", "ham"),
]
texts = [m for m, _ in messages]
labels = [l for _, l in messages]

# 2. Features: turn each message into word counts the model can do maths on.
vectorizer = CountVectorizer(lowercase=True)
X = vectorizer.fit_transform(texts)
print(f"Vocabulary size (number of features): {len(vectorizer.vocabulary_)}")

# 3. Split into training data (to learn from) and test data (to check on).
X_train, X_test, y_train, y_test = train_test_split(
    X, labels, test_size=0.25, random_state=7, stratify=labels)

# 4. Train (the algorithm learns) and produce a model.
model = MultinomialNB()
model.fit(X_train, y_train)

# 5. Evaluate on data the model has never seen.
pred = model.predict(X_test)
print(f"Accuracy on unseen test messages: {accuracy_score(y_test, pred):.2f}")

# 6. Inference: use the model on brand new messages.
new = ["Free money waiting, click now", "Agenda for the security review meeting"]
for msg, label in zip(new, model.predict(vectorizer.transform(new))):
    print(f"{label.upper():5} <- {msg}")

# 7. Peek inside: which words push a message towards spam?
import numpy as np
words = np.array(vectorizer.get_feature_names_out())
spam_idx = list(model.classes_).index("spam")
log_ratio = model.feature_log_prob_[spam_idx] - model.feature_log_prob_[1 - spam_idx]
print("Most 'spammy' words:", ", ".join(words[np.argsort(log_ratio)[-8:]][::-1]))
print("Most 'hammy' words:", ", ".join(words[np.argsort(log_ratio)[:8]]))
