import os

# Configurable settings
models = [
    "allenai/olmo-3.1-32b-instruct",
    "minimax/minimax-m2.1",
    "z-ai/glm-4.7",
    "google/gemini-3-flash-preview",
    "mistralai/mistral-small-creative",
    "xiaomi/mimo-v2-flash",
    "nvidia/nemotron-3-nano-30b-a3b",
    "openai/gpt-5.2-pro",
    "z-ai/glm-4.6v",
    "deepseek/deepseek-v3.2",
    "tngtech/tng-r1t-chimera",
    "anthropic/claude-opus-4.5",
    "allenai/olmo-3-32b-think",
    "google/gemini-3-pro-preview",
    "moonshotai/kimi-k2-thinking",
    "openai/gpt-oss-safeguard-20b",
    "liquid/lfm2-8b-a1b",
    "anthropic/claude-haiku-4.5",
    "openai/o3-deep-research",
    "baidu/ernie-4.5-21b-a3b-thinking",
    "qwen/qwen3-vl-30b-a3b-thinking",
    "openai/gpt-5-pro",
    "anthropic/claude-sonnet-4.5",
    'google/gemini-2.5-flash',
    'x-ai/grok-4.1-fast',
    'openai/gpt-oss-120b',
    'deepseek/deepseek-chat-v3-0324',
    'qwen/qwen3-235b-a22b-2507',
    'meta-llama/llama-3.1-8b-instruct',
    'meta-llama/llama-3.3-70b-instruct',
    'mistralai/mistral-small-3.2-24b-instruct',
    'google/gemma-3-27b-it',
]

api_key = os.environ.get('OPENROUTER_API_KEY')