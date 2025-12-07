# Chatbot with Sentiment Analysis

## Objective

This project implements a rule-based chatbot that conducts a conversation with a user and performs
sentiment analysis on the interaction.

The application:

- Analyzes sentiment for each individual user message
- Maintains full conversation history
- Generates an overall sentiment for the entire conversation

## Technologies Used

- Python 3
- TextBlob (for sentiment analysis)

## How to Run the Project

1. Create and activate a virtual environment (optional but recommended)
2. Install dependencies:
3. Run the chatbot:

4. Type `exit` or `quit` to end the conversation and see the final sentiment summary.

## Sentiment Analysis Logic

Each user message is analyzed using TextBlob, which provides a polarity score
between -1.0 (very negative) and +1.0 (very positive).

Sentiment labels are assigned as:

- Score > 0.1 → Positive
- Score < -0.1 → Negative
- Otherwise → Neutral

The overall conversation sentiment is calculated by averaging the sentiment
scores of all user messages and applying the same thresholds.

## Additional Notes

The chatbot uses a simple rule-based response system and is designed with a
modular structure for easy extension and maintenance.
