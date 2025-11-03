"""Model handler for Granite-4.0-H-1B"""

import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from typing import Optional, Dict, Any, Iterator
import logging
from pathlib import Path
import sys

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from backend.config import settings
from backend.utils import format_chat_history, logger


class GraniteModelHandler:
    """Handler for loading and running inference with Granite-4.0-H-1B"""

    def __init__(self):
        self.model = None
        self.tokenizer = None
        self.device = None
        self.model_info = {}

    def load_model(self) -> bool:
        """
        Load the Granite-4.0-H-1B model and tokenizer.

        Returns:
            True if successful, False otherwise
        """
        try:
            logger.info(f"Loading model: {settings.MODEL_NAME}")

            # Set device
            if settings.DEVICE == "cuda" and torch.cuda.is_available():
                self.device = "cuda"
                logger.info(f"Using CUDA device: {torch.cuda.get_device_name(0)}")
            else:
                self.device = "cpu"
                logger.info("Using CPU device")

            # Set dtype
            dtype_map = {
                "bfloat16": torch.bfloat16,
                "float16": torch.float16,
                "float32": torch.float32
            }
            torch_dtype = dtype_map.get(settings.TORCH_DTYPE, torch.bfloat16)

            # Load tokenizer
            logger.info("Loading tokenizer...")
            self.tokenizer = AutoTokenizer.from_pretrained(
                settings.MODEL_NAME,
                revision=settings.MODEL_REVISION,
                cache_dir=settings.CACHE_DIR,
                trust_remote_code=True
            )

            # Load model
            logger.info("Loading model (this may take a few minutes)...")
            self.model = AutoModelForCausalLM.from_pretrained(
                settings.MODEL_NAME,
                revision=settings.MODEL_REVISION,
                dtype=torch_dtype,
                device_map="auto" if self.device == "cuda" else None,
                cache_dir=settings.CACHE_DIR,
                trust_remote_code=True
            )

            if self.device == "cpu":
                self.model = self.model.to(self.device)

            self.model.eval()

            # Store model info
            self.model_info = {
                "model_name": settings.MODEL_NAME,
                "device": str(self.device),
                "dtype": str(torch_dtype),
                "parameters": sum(p.numel() for p in self.model.parameters()),
                "vocab_size": self.tokenizer.vocab_size,
                "max_context": settings.MAX_CONTEXT_LENGTH
            }

            logger.info("Model loaded successfully!")
            logger.info(f"Model parameters: {self.model_info['parameters']:,}")

            return True

        except Exception as e:
            logger.error(f"Error loading model: {str(e)}")
            return False

    def generate(
        self,
        messages: list,
        max_new_tokens: Optional[int] = None,
        temperature: Optional[float] = None,
        top_p: Optional[float] = None,
        top_k: Optional[int] = None,
        repetition_penalty: Optional[float] = None,
        do_sample: bool = True
    ) -> str:
        """
        Generate a response from the model.

        Args:
            messages: List of message dictionaries
            max_new_tokens: Maximum tokens to generate
            temperature: Sampling temperature
            top_p: Nucleus sampling parameter
            top_k: Top-k sampling parameter
            repetition_penalty: Repetition penalty
            do_sample: Whether to use sampling

        Returns:
            Generated text
        """
        if not self.model or not self.tokenizer:
            raise RuntimeError("Model not loaded. Call load_model() first.")

        # Format input
        prompt = format_chat_history(messages)

        # Tokenize
        inputs = self.tokenizer(
            prompt,
            return_tensors="pt",
            truncation=True,
            max_length=settings.MAX_CONTEXT_LENGTH
        )
        inputs = {k: v.to(self.device) for k, v in inputs.items()}

        # Set generation parameters
        gen_kwargs = {
            "max_new_tokens": max_new_tokens or settings.DEFAULT_MAX_TOKENS,
            "temperature": temperature or settings.DEFAULT_TEMPERATURE,
            "top_p": top_p or settings.DEFAULT_TOP_P,
            "top_k": top_k or settings.DEFAULT_TOP_K,
            "repetition_penalty": repetition_penalty or settings.DEFAULT_REPETITION_PENALTY,
            "do_sample": do_sample,
            "pad_token_id": self.tokenizer.eos_token_id,
        }

        # Log generation start
        logger.info(f"Starting generation with max_tokens={gen_kwargs['max_new_tokens']}, device={self.device}")

        # Generate
        try:
            with torch.no_grad():
                outputs = self.model.generate(**inputs, **gen_kwargs)

            logger.info("Generation completed successfully")

            # Decode
            generated_text = self.tokenizer.decode(
                outputs[0][inputs["input_ids"].shape[1]:],
                skip_special_tokens=True
            )

            return generated_text.strip()

        except Exception as e:
            logger.error(f"Generation failed: {str(e)}")
            raise

    def generate_stream(
        self,
        messages: list,
        max_new_tokens: Optional[int] = None,
        temperature: Optional[float] = None,
        top_p: Optional[float] = None,
        top_k: Optional[int] = None,
        repetition_penalty: Optional[float] = None,
        do_sample: bool = True
    ) -> Iterator[str]:
        """
        Generate a streaming response from the model.

        Args:
            messages: List of message dictionaries
            max_new_tokens: Maximum tokens to generate
            temperature: Sampling temperature
            top_p: Nucleus sampling parameter
            top_k: Top-k sampling parameter
            repetition_penalty: Repetition penalty
            do_sample: Whether to use sampling

        Yields:
            Generated text chunks
        """
        if not self.model or not self.tokenizer:
            raise RuntimeError("Model not loaded. Call load_model() first.")

        # Format input
        prompt = format_chat_history(messages)

        # Tokenize
        inputs = self.tokenizer(
            prompt,
            return_tensors="pt",
            truncation=True,
            max_length=settings.MAX_CONTEXT_LENGTH
        )
        inputs = {k: v.to(self.device) for k, v in inputs.items()}

        # Set generation parameters
        gen_kwargs = {
            "max_new_tokens": max_new_tokens or settings.DEFAULT_MAX_TOKENS,
            "temperature": temperature or settings.DEFAULT_TEMPERATURE,
            "top_p": top_p or settings.DEFAULT_TOP_P,
            "top_k": top_k or settings.DEFAULT_TOP_K,
            "repetition_penalty": repetition_penalty or settings.DEFAULT_REPETITION_PENALTY,
            "do_sample": do_sample,
            "pad_token_id": self.tokenizer.eos_token_id,
        }

        # Generate with streaming
        input_length = inputs["input_ids"].shape[1]

        with torch.no_grad():
            for output in self.model.generate(**inputs, **gen_kwargs, return_dict_in_generate=True):
                if hasattr(output, 'sequences'):
                    generated_text = self.tokenizer.decode(
                        output.sequences[0][input_length:],
                        skip_special_tokens=True
                    )
                    yield generated_text.strip()

    def get_info(self) -> Dict[str, Any]:
        """Get model information"""
        return self.model_info

    def unload_model(self):
        """Unload the model from memory"""
        if self.model:
            del self.model
            self.model = None
        if self.tokenizer:
            del self.tokenizer
            self.tokenizer = None
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
        logger.info("Model unloaded from memory")


# Global model handler instance
model_handler = GraniteModelHandler()
