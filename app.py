positive_words = ["good", "happy", "great", "excellent", "love"]
negative_words = ["bad", "sad", "terrible", "hate", "angry"]

text = input("Enter your sentence: ").lower()

score = 0

for word in positive_words:
    if word in text:
        score += 1

for word in negative_words:
    if word in text:
        score -= 1
if score > 0:
    print("Sentiment: Positive 😊")
elif score < 0:
    print("Sentiment: Negative 😡")
else:
    print("Sentiment: Neutral 😐")
