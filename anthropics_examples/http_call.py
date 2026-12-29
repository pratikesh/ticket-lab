import httpx
import os
from dotenv import load_dotenv
 
load_dotenv()  # Must run BEFORE importing your other module
 

headers = {
    "x-api-key": os.getenv("ANTHROPIC_API_KEY"),                # who you are (your key)
    "anthropic-version": "2026-10-21",        # which version of the API we're speaking
    "content-type": "application/json",
}
body = {
    "model": "claude-haiku-5-5",
    "max_tokens": 1024,
    "output_config": {"effort": "low"},       # easy task, so think less (Week 1, sections 5 and 9)
    "system": "Sort the ticket into one category: billing, technical, account, other. Reply with the word only.",
    "messages": [{"role": "user", "content": "<ticket>I was charged twice.</ticket>"}],
}
resp = httpx.post("https://api.anthropic.com/v1/messages", headers=headers, json=body, timeout=60)
data = resp.json()
print(data["content"], data["usage"])

#output
[{'type': 'text', 'text': 'billing'}] {'input_tokens': 55, 'cache_creation_input_tokens': 0, 'cache_read_input_tokens': 0, 'cache_creation': {'ephemeral_5m_input_tokens': 0, 'ephemeral_1h_input_tokens': 0}, 'output_tokens': 4, 'output_tokens_details': {'thinking_tokens': 0}, 'service_tier': 'standard', 'inference_geo': 'global', 'speed': 'standard'}