from textblob import TextBlob

def get_sentiment_score(text: str) -> float:
    """
    Analyzes the sentiment of the given text and returns a sentiment score.
    
    Parameters:
    text (str): The text to analyze.
    
    Returns:
    float: The sentiment polarity score ranging from -1.0 (very negative) to 1.0 (very positive).
    """
    blob = TextBlob(text)
    return blob.sentiment.polarity


def get_sentiment_label(score: float) -> str:
    """
    Converts a sentiment score into a sentiment label.
    
    Parameters:
    score (float): The sentiment polarity score.
    
    Returns:
    str: The sentiment label ('positive', 'negative', 'neutral').
    """
    if score > 0.1:
        return 'positive'
    elif score < -0.1:
        return 'negative'
    else:
        return 'neutral'
    

def analyze_sentiment(text: str) -> dict:
    """
    Analyzes the sentiment of the given text and returns both the score and label.
    
    Parameters:
    text (str): The text to analyze.
    
    Returns:
    dict: A dictionary containing the sentiment score and label.
    """
    score = get_sentiment_score(text)
    label = get_sentiment_label(score)
    return {'score': score, 'label': label}


# Example usage
if __name__ == "__main__":
    sample_text = "I love programming! It's so much fun."
    sample_text2 = "I hate bugs in my code. They are so frustrating."

    sentiment_analysis = analyze_sentiment(sample_text)
    print(f"Sentiment Analysis: {sentiment_analysis}")

    sentiment_analysis2 = analyze_sentiment(sample_text2)
    print(f"Sentiment Analysis: {sentiment_analysis2}")