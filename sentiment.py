from textblob import TextBlob

def analyze(text):
    blob = TextBlob(text)
    score = blob.sentiment.polarity
    
    print(f"Text: {text}")
    print(f"Polarity Score: {score}")

    if score > 0:
        return "Positive 😊"
    elif score < 0:
        return "Negative 😞"
    else:
        return "Neutral 😐"

# Test cases
sentences = [
    "I love this product!",
    "This is the worst experience ever.",
    "The movie was okay, not bad.",
    "Absolutely amazing service!",
    "I hate this app.",
    "ohhh bullshit."
]

for s in sentences:
    result = analyze(s)
    print(f"Result: {result}")
    print("-" * 40)