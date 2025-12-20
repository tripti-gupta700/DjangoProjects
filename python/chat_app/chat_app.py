CHAT_FILE = "chat_history.txt"


def save_message(sender, message):
    with open(CHAT_FILE, "a") as file:
        file.write(f"{sender}: {message}\n")


def display_chat_history():
    try:
        with open(CHAT_FILE, "r") as file:
            print("\n--- Previous Chat History ---")
            print(file.read())
    except FileNotFoundError:
        print("\nNo previous chat history found.")


def chat():
    print("Simple Chat Application (Type 'exit' to stop)\n")

    display_chat_history()

    while True:
        user1_msg = input("User1: ")
        if user1_msg.lower() == "exit":
            break
        save_message("User1", user1_msg)

        user2_msg = input("User2: ")
        if user2_msg.lower() == "exit":
            break
        save_message("User2", user2_msg)

    print("\nChat ended. Messages saved successfully.")


chat()
