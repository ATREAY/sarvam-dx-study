"""Task 5: the official Sarvam quickstart example, copied UNCHANGED.

Source: https://docs.sarvam.ai/api-reference-docs/getting-started/quickstart
(section "Make Your First API Call", read 2026-11-26)

Rule for the study: run this exactly as published first. If it fails, record the
failure in data/observation_log.csv BEFORE you fix anything.
"""
import os
from sarvamai import SarvamAI

client = SarvamAI(
    api_subscription_key=os.environ["SARVAM_API_KEY"],
)

response = client.chat.completions(
    model="sarvam-105b-conversations",
    messages=[
        {"role": "user", "content": "What is the capital of India?"}
    ],
)

print(response.choices[0].message.content)
