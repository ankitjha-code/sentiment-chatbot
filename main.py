from sentiment import analyze_sentiment, get_sentiment_label
from chatbot import generate_bot_response


def compute_overall_conversation_sentiment(conversation_history):
    """
    Tier 1:
    Uses ALL user messages to compute the overall sentiment of the conversation.
    """
    user_messages = [
        msg for msg in conversation_history
        if msg["sender"] == "user"
    ]

    if not user_messages:
        return {
            "average_score": 0.0,
            "overall_label": "Neutral"
        }

    total_score = sum(msg["sentiment_score"] for msg in user_messages)
    avg_score = total_score / len(user_messages)

    overall_label = get_sentiment_label(avg_score)

    return {
        "average_score": avg_score,
        "overall_label": overall_label
    }


def summarize_mood_trend(conversation_history):
    """
    Tier 2 (optional enhancement):
    Summarises whether the user's mood improved, worsened, or stayed stable.
    """
    user_scores = [
        msg["sentiment_score"]
        for msg in conversation_history
        if msg["sender"] == "user"
    ]

    if len(user_scores) < 2:
        return "Not enough data to detect a mood trend."

    start = user_scores[0]
    end = user_scores[-1]

    # You can tweak these thresholds
    if end > start + 0.2:
        return "Mood improved over the conversation."
    elif end < start - 0.2:
        return "Mood worsened over the conversation."
    else:
        return "Mood remained mostly stable."


def print_message_sentiment(user_text, sentiment_result):
    """
    Helper: prints the user message with its sentiment (Tier 2).
    """
    label = sentiment_result["label"]
    score = sentiment_result["score"]
    print(f'You: {user_text}')
    print(f'  → Sentiment: {label} (score = {score:.2f})')


def run_chat():
    print("Chatbot: Hello! I am your support assistant.")
    print("Type 'exit' or 'quit' to end the chat.\n")

    # This will store full conversation history
    conversation_history = []

    while True:
        user_input = input("You: ")

        # Exit condition
        if user_input.strip().lower() in ["exit", "quit"]:
            print("\nChatbot: Ending conversation. Let me analyze your overall sentiment...\n")
            break

        # --- Tier 2: per-message sentiment analysis ---
        sentiment_result = analyze_sentiment(user_input)

        # Store user message + sentiment
        conversation_history.append({
            "sender": "user",
            "text": user_input,
            "sentiment_score": sentiment_result["score"],
            "sentiment_label": sentiment_result["label"]
        })

        # Print message with sentiment
        print_message_sentiment(user_input, sentiment_result)

        # Generate bot reply
        bot_reply = generate_bot_response(user_input)
        print(f"Chatbot: {bot_reply}\n")

        # Store bot message
        conversation_history.append({
            "sender": "bot",
            "text": bot_reply
        })

    # --- Tier 1: overall conversation sentiment ---
    overall = compute_overall_conversation_sentiment(conversation_history)

    print("========== Conversation Summary ==========")
    print(
        f"Overall conversation sentiment: {overall['overall_label']} "
        f"(average score = {overall['average_score']:.2f})"
    )

    # Tier 2 optional summary of mood trend
    trend_summary = summarize_mood_trend(conversation_history)
    print(f"Mood trend: {trend_summary}")
    print("==========================================")



if __name__ == "__main__":
    run_chat()
