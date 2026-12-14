from datetime import datetime


def jarvis_reply(user_text: str) -> str:
    text = user_text.strip().lower()
    now = datetime.now()

    if text in ("hi", "hello", "hey", "vanakkam"):
        return "Vanakkam! JARVIS ready. Enna help venum?"

    if "time" in text or "neram" in text:
        return f"Ippo neram: {now.strftime('%I:%M %p')}"

    if "date" in text or "thethi" in text:
        return f"Innaikku thethi: {now.strftime('%A, %d %B %Y')}"

    if "jarvis" in text or "assistant" in text:
        return "Solunga, naan ketkuren."

    return "Idhu enakku puriyala. 'time', 'date', illai 'hi' nu kettup paarunga."


if __name__ == "__main__":
    print("JARVIS started. Type 'exit' to stop.")
    while True:
        query = input("You: ")
        if query.strip().lower() in ("exit", "quit", "bye"):
            print("JARVIS: Sari, apram paakkalam!")
            break
        print("JARVIS:", jarvis_reply(query))