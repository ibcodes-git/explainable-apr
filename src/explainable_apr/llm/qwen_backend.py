"""
Qwen backend for real LLM inference.

This backend loads Qwen2.5-Coder using Hugging Face Transformers
and implements the common GenerationBackend interface.
"""

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from explainable_apr.config.settings import MODEL_ID
from explainable_apr.llm.backend import GenerationBackend


class QwenBackend(GenerationBackend):
    """Generate text using Qwen2.5-Coder."""

    def __init__(self) -> None:
        """Load the tokenizer and model."""

        self.tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)

        self.model = AutoModelForCausalLM.from_pretrained(
            MODEL_ID,
            torch_dtype="auto",
            device_map="auto",
        )

    def generate(
        self,
        prompt: str,
        *,
        temperature: float,
        max_new_tokens: int,
        top_p: float,
    ) -> str:
        """Generate a response using Qwen."""

        messages = [
            {
                "role": "system",
                "content": (
                    "You are an expert software engineering assistant "
                    "specialized in automated program repair."
                ),
            },
            {
                "role": "user",
                "content": prompt,
            },
        ]

        text = self.tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True,
        )

        model_inputs = self.tokenizer(
            [text],
            return_tensors="pt",
        ).to(self.model.device)

        with torch.no_grad():
            generated_ids = self.model.generate(
                **model_inputs,
                max_new_tokens=max_new_tokens,
                temperature=temperature,
                top_p=top_p,
                do_sample=True,
            )

        generated_ids = [
            output_ids[len(input_ids):]
            for input_ids, output_ids in zip(
                model_inputs.input_ids,
                generated_ids,
            )
        ]

        response = self.tokenizer.batch_decode(
            generated_ids,
            skip_special_tokens=True,
        )[0]

        return response