print("Mini Chatbot Project Started")

# Mini Chatbot Using Python
# Internship Project

def greet_user():
    print("Chatbot: Hello! I am your Mini Chatbot 🤖")
    print("Chatbot: Type 'bye', 'exit', or 'quit' to end the chat.\n")


def chatbot_response(user_input):
    user_input = user_input.lower()

    # Greeting responses
    if user_input in ["hi", "hello", "hey", "good morning", "good evening"]:
        return "Hello! How can I help you?"

    # FAQ responses
    elif "your name?" in user_input:
        return "My name is Mini Chatbot."

    elif "what can you do?" in user_input:
        return "I can answer basic questions and help you learn Python."

    elif "who created you?" in user_input:
        return "I was created as part of a Python internship project."

    elif "what is python?" in user_input:
        return "Python is a programming language used for web development, AI, and data analysis."

    elif "how can you help me?" in user_input:
        return "I can answer FAQs and demonstrate how chatbots work."
        
    elif "what are the python libraries for data analytics?" in user_input:
        return "pandas, numpy, matplotlib, seaborn, scipy and scikit learn are python libraries for data analytics."
        
    elif "this chatbot is legal?" in user_input:
        return "Yes, it is legally and regulatory protected by the government."
    
    # Exit condition
    elif user_input in ["bye", "exit", "quit","thank you"]:
        return "Goodbye! Have a great day 😊"

    # Default response
    else:
        return "Sorry, I didn't understand that. Please try again."


def start_chatbot():
    greet_user()

    while True:
        user_input = input("You: ")

        response = chatbot_response(user_input)
        print("Chatbot:", response)

        if user_input.lower() in ["bye", "exit", "quit"]:
            break


# Program starts here
if __name__ == "__main__":
    start_chatbot()
