"""Utility functions for Granite-4.0 WebUI"""

import logging
from typing import List, Dict, Any
from datetime import datetime


# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def format_chat_history(messages: List[Dict[str, str]]) -> str:
    """
    Format chat history into Granite's expected format.

    Args:
        messages: List of message dictionaries with 'role' and 'content'

    Returns:
        Formatted chat string
    """
    formatted = ""
    for msg in messages:
        role = msg.get("role", "user")
        content = msg.get("content", "")
        formatted += f"<|start_of_role|>{role}<|end_of_role|>{content}<|end_of_text|>\n"

    # Add assistant role start for generation
    formatted += "<|start_of_role|>assistant<|end_of_role|>"
    return formatted


def count_tokens_estimate(text: str) -> int:
    """
    Rough estimation of token count (actual tokenizer should be used for precision).

    Args:
        text: Input text

    Returns:
        Estimated token count
    """
    # Rough estimate: ~4 characters per token
    return len(text) // 4


def truncate_context(messages: List[Dict[str, str]], max_tokens: int) -> List[Dict[str, str]]:
    """
    Truncate message history to fit within context window.

    Args:
        messages: List of messages
        max_tokens: Maximum token limit

    Returns:
        Truncated message list
    """
    total_tokens = 0
    truncated = []

    # Keep messages from most recent, working backwards
    for msg in reversed(messages):
        msg_tokens = count_tokens_estimate(msg.get("content", ""))
        if total_tokens + msg_tokens > max_tokens:
            break
        truncated.insert(0, msg)
        total_tokens += msg_tokens

    return truncated


def validate_generation_params(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    Validate and sanitize generation parameters.

    Args:
        params: Generation parameters

    Returns:
        Validated parameters
    """
    validated = {}

    # Temperature
    if "temperature" in params:
        validated["temperature"] = max(0.0, min(2.0, float(params["temperature"])))

    # Top-p
    if "top_p" in params:
        validated["top_p"] = max(0.0, min(1.0, float(params["top_p"])))

    # Top-k
    if "top_k" in params:
        validated["top_k"] = max(1, min(100, int(params["top_k"])))

    # Max tokens
    if "max_new_tokens" in params:
        validated["max_new_tokens"] = max(1, min(4096, int(params["max_new_tokens"])))

    # Repetition penalty
    if "repetition_penalty" in params:
        validated["repetition_penalty"] = max(1.0, min(2.0, float(params["repetition_penalty"])))

    # Do sample
    if "do_sample" in params:
        validated["do_sample"] = bool(params["do_sample"])

    return validated


def get_timestamp() -> str:
    """Get current timestamp in ISO format"""
    return datetime.utcnow().isoformat()
