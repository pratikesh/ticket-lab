import anthropic;
import asyncio, time


# The async way: all calls at once
SYSTEM = "Sort the ticket into one category: billing, technical, account, other. Reply with the word only."
TICKETS = [
    "I was charged twice this month.",
    "App crashes when I upload a photo.",
    "How do I change my email address?",
    "Do you have an office in Pune?",
    "Refund please, the app never loads after I paid",
]
async_client = anthropic.AsyncAnthropic()          # the async version of the same client
async def classify(ticket):
    response = await async_client.messages.create(  # the only real change: "await"
        model="claude-haiku-5-5",
        max_tokens=1024,
        output_config={"effort": "low"},
        system=SYSTEM,
        messages=[{"role": "user", "content": f"<ticket>{ticket}</ticket>"}],
    )
    return "".join(b.text for b in response.content if b.type == "text")

async def main():
    start = time.perf_counter()
    answers = await asyncio.gather(*[classify(t) for t in TICKETS])
    print(answers, f"{time.perf_counter() - start:.1f}s")

asyncio.run(main())


#output
#['billing', 'technical', 'account', 'other', 'billing'] 7.9s
#['billing', 'technical', 'account', 'other', 'billing'] 1.2s