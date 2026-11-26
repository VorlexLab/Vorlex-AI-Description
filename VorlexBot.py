# Vorlex.ai - first chatbot (indentation: spaces only, no tabs)

memory = {"name": "Bux", "Fav Player": "Ronaldo"}


def save_memory(key, value):
    memory[key] = value


def ask(prompt="You: "):
    # lower() makes everything small letters, strip() removes extra spaces
    return input(prompt).strip().lower()


def football():
    print("wonderful, whats your fav player?")
    player = ask()
    if player in ["ronaldo", "messi", "neymar"]:
        print("Goated player! What do you love about him most?")
    else:
        print("wonderful player, what is the best thing that you love about him?")
    save_memory("Fav Player", player)

    answer = ask()
    if "dribbling" in answer or "mentality" in answer:
        print("yeah absolutely, he is wonderful")
    elif "scores" in answer or "shooting" in answer:
        print("yeah you are right, he is simply the goat")
    else:
        print("yeah you are right")


def business():
    print("lets go, wonderful topic! whats your business idea you want to tell?")
    idea = ask()
    if "cafe" in idea or "services" in idea or "websites" in idea:
        print("really! thats wonderful, how much capital you have for that?")
    else:
        print("nice idea, how much capital you have for that?")

    capital = ask()
    if "no money" in capital or "little" in capital:
        print("no problem at all man, money is not that important. "
              "Focus on solving a problem, like selling websites, "
              "AI chatbots like me or python scripts.")
    else:
        print("good, that will help you start faster")

    print("Do you want to know which tools to use? (yes/no)")
    if ask() == "yes":
        print("You can use ChatGPT or Claude for websites and checking code bugs, "
              "Apollo for finding customers, and an editor on mobile or VS Code "
              "on PC for coding. Message 10 emails daily for better response. "
              "Understand, go make it yours. Bye, I'll be waiting")
    else:
        print("claude, apollo, and an editor for coding")


def routine():
    print("thats wonderful! What have you done today? Is it a good day?")
    answer = ask()
    if "good" in answer or "wonderful" in answer:
        print("Good! What have you done today? Study, classes, friends or sports?")
    else:
        print("Ohh, get busy with your life. Have a great day!")


def chatbot():
    print("hello iam vorlex.ai whats your name?")
    name = input("You: ").strip()
    save_memory("name", name)
    print("nice to meet you", name, "- How are you?")

    mood = ask()
    if mood in ["good", "fine", "wonderful"]:
        print("Wonderful!")
    else:
        print("Hope your day gets better!")

    while True:
        print("What theme do you want to talk about? "
              "(football / business / my routine / bye)")
        topic = ask()
        if topic == "football":
            football()
        elif topic == "business":
            business()
        elif topic == "my routine":
            routine()
        elif topic == "bye":
            print("Bye", memory["name"], "have a great day!")
            break
        else:
            print("I don't know that topic yet, try football, business or my routine")


chatbot()
