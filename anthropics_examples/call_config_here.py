import httpx
import os
from dotenv import load_dotenv
from config_file import get_settings
from logging_setup import setup_logging
import logging

load_dotenv()  # Must run BEFORE importing your other module

def call_configuration():
    settings = get_settings();
    inpout = "Hello Logger"
    setup_logging() #setup log
    logger = logging.getLogger(__name__)
    logger.info("Sending request to Anthropic API using model %s", settings.llm_model)
    logger.debug(
        "Preparing Anthropic request | model=%s | timeout=%ss | prompt_len=%d",
        settings.llm_model,
        settings.timeout_s,
        len(inpout)
    )
    
    logger.warning("Rate limited by Anthropic API (HTTP 429). Retry-After: 10")
    logger.error("Anthropic API request timed out after 10")
    logger.critical("Authentication failed (HTTP %s). Check ANTHROPIC_API_KEY immediately!", 100)
    # headers = {
    #     "x-api-key": settings.anthropic_api_key.get_secret_value(),                # who you are (your key)
    #     "anthropic-version": "2026-10-21",        # which version of the API we're speaking
    #     "content-type": "application/json",
    # }
    # body = {
    #     "model": "claude-haiku-5-5",
    #     "max_tokens": 1024,
    #     "output_config": {"effort": "low"},       # easy task, so think less (Week 1, sections 5 and 9)
    #     "system": "Sort the ticket into one category: billing, technical, account, other. Reply with the word only.",
    #     "messages": [{"role": "user", "content": "<ticket>I was charged twice.</ticket>"}],
    # }
    # resp = httpx.post("https://api.anthropic.com/v1/messages", headers=headers, json=body, timeout=60)
    # data = resp.json()
    # print(data["content"], data["usage"])

call_configuration();
# #output
#[{'type': 'text', 'text': 'billing'}] {'input_tokens': 55, 'cache_creation_input_tokens': 0, 'cache_read_input_tokens': 0, 'cache_creation': {'ephemeral_5m_input_tokens': 0, 'ephemeral_1h_input_tokens': 0}, 'output_tokens': 4, 'output_tokens_details': {'thinking_tokens': 0}, 'service_tier': 'standard', 'inference_geo': 'global', 'speed': 'standard'}