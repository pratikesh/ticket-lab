import asyncio, time
import anthropic

SYSTEM = "Sort the ticket into one category: billing, technical, account, other. Reply with the word only."
TICKETS = [
    "I was charged twice this month.",
    "App crashes when I upload a photo.",
    "How do I change my email address?",
    "Do you have an office in Pune?",
    "Refund please, the app never loads after I paid",
]

# The old way (Week 1): one call at a time
client = anthropic.Anthropic()

def classify_sync(ticket):
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=1024,
        output_config={"effort": "low"},          # an easy task, so think less (Week 1)
        system=SYSTEM,
        messages=[{"role": "user", "content": f"<ticket>{ticket}</ticket>"}],
    )
    return "".join(b.text for b in response.content if b.type == "text")

if __name__ == "__main__":
    start = time.perf_counter()
    answers = [classify_sync(t) for t in TICKETS]
    print(answers, f"{time.perf_counter() - start:.1f}s")


#output

# billing 0.9s
# technical 1.8s
# account 2.4s
# other 3.2s
# billing 4.0s