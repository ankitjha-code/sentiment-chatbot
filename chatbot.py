def generate_bot_response(user_message: str) -> str:
    """
    Generates a simple rule-based response based on user input.
    """

    message = user_message.lower()

    # Greetings
    if any(word in message for word in ["hi", "hello", "hey"]):
        return "Hello! How can I help you today?"

    # Help / support
    elif "help" in message:
        return "Sure, I'm here to help. Please tell me your issue."

    # Pricing related
    elif any(word in message for word in ["price", "cost", "charges"]):
        return "Our pricing depends on the plan you choose. Could you be more specific?"

    # Complaints / negative signals
    elif any(word in message for word in ["bad", "worst", "disappointed", "hate"]):
        return "I'm sorry to hear that. Your feedback is important to us."

    # Appreciation
    elif any(word in message for word in ["thanks", "thank you"]):
        return "You're welcome! Let me know if you need anything else."

    # Exit intent
    elif any(word in message for word in ["bye", "goodbye"]):
        return "Goodbye! Have a nice day."

    # Default response
    else:
        return "I understand. Could you tell me a bit more about it?"
# Example usage
if __name__ == "__main__":
    user_inputs = [
        "Hi there!",
        "Can you help me with my account?",
        "What is the price of your premium plan?",
        "I am very disappointed with your service.",
        "Thank you for your assistance.",
        "Goodbye!"
    ]

    for user_message in user_inputs:
        response = generate_bot_response(user_message)
        print(f"User: {user_message}\nBot: {response}\n")   