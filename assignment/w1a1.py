#print(bool("False"), bool(0.0), bool([0]), bool(" "))
#o/p true false true true

# bool() checks whether a value is “truthy” or “falsy” in Python:
# "False" → True: it’s a non-empty string. Python doesn’t interpret the word as a boolean.
# 0.0 → False: zero is falsy.
# [0] → True: the list has an item, even though that item is zero.
# " " → True: it contains a space, so the string isn’t empty.


def add_msg(msg, history=[]):
    history.append(msg)
    return history

a = add_msg("hi") #hi
print(a);
b = add_msg("yo") #yo
print(b)
print(a is b, len(a))  
#o/ptrue , 2 



reply = {"category": "billing", "confidence": 0.0}
a = reply.get("confidence") or 0.5 #0.0
b = reply.get("confidence", 0.5)
c = {"confidence": None}.get("confidence", 0.5)
print(a, b, c)


blocks = [{"type": "thinking"}, {"type": "text", "text": "billing"}]
texts = (b["text"] for b in blocks if b["type"] == "text")
print(len(list(texts)), len(list(texts)))


MAX_STEPS = 3
for step in range(MAX_STEPS):
    if step == 5:
        break
else:
    print("gave up at", step)



def call():
    try:
        print("calling")
        return "answer"
    finally:
        print("cleanup")

print(call())


handlers = {}
for name in ["billing", "refund"]:
    def handler():
        return name
    handlers[name] = handler

print(handlers["billing"]())


import json
data = json.loads(json.dumps({1: "x", "pair": (1, 2)}))
print(data);
print(data.get(1), data["pair"] == (1, 2))


class Agent:
    history = []

    def __init__(self, name):
        self.name = name

    def say(self, text):
        self.history.append(text)

sorter, helper = Agent("sorter"), Agent("helper")
sorter.say("hi")
print(len(helper.history))


from functools import lru_cache

calls = 0

@lru_cache
def load_settings(env):
    global calls
    calls += 1
    return {"model": "opus"}

s = load_settings("prod")
s["model"] = "haiku"
print(load_settings("prod"), calls)