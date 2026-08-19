"""
Qwen / 通义千问 LLM Provider

Wrapper for Alibaba Cloud DashScope Qwen API provider.
"""

from typing import Any, Dict, Optional, Union

from ..semantic_extract.providers import QwenProvider
from ..utils.exceptions import ProcessingError
from ..utils.logging import get_logger

logger = get_logger("llms.qwen")


class Qwen:
    """
    Qwen / 通义千问 LLM provider wrapper.
    
    Provides clean interface to Alibaba Cloud DashScope API for text generation.
    
    Example:
        >>> from semantica.llms import Qwen
        >>> qwen = Qwen(model="qwen-plus", api_key="your-key")
        >>> response = qwen.generate("解释什么是因果推理。")
    """

    def __init__(
        self,
        model: str = "qwen-plus",
        api_key: Optional[str] = None,
        base_url: str = "https://dashscope.aliyuncs.com/compatible-mode/v1",
        **kwargs
    ):
        """
        Initialize Qwen provider.

        Args:
            model: Model name (default: "qwen-plus", e.g. "qwen-max", "qwen-turbo", "qwen2.5-72b-instruct")
            api_key: DashScope API key (default: from DASHSCOPE_API_KEY or QWEN_API_KEY env var)
            base_url: DashScope base URL
            **kwargs: Additional provider options
        """
        self.provider = QwenProvider(api_key=api_key, model=model, base_url=base_url, **kwargs)
        self.model = model
        self.api_key = api_key
        self.base_url = base_url

    def is_available(self) -> bool:
        """Check if Qwen provider is available."""
        return self.provider.is_available()

    def generate(self, prompt: str, **kwargs) -> str:
        """
        Generate text from prompt.

        Args:
            prompt: Input prompt text
            **kwargs: Generation options

        Returns:
            Generated text response
        """
        if not self.is_available():
            raise ProcessingError(
                "Qwen provider not available. Set DASHSCOPE_API_KEY or QWEN_API_KEY or pass api_key."
            )
        return self.provider.generate(prompt, **kwargs)

    def generate_structured(self, prompt: str, **kwargs) -> Union[Dict[str, Any], list]:
        """
        Generate structured JSON output.

        Args:
            prompt: Input prompt text
            **kwargs: Generation options

        Returns:
            Parsed JSON response as dictionary or list
        """
        if not self.is_available():
            raise ProcessingError(
                "Qwen provider not available. Set DASHSCOPE_API_KEY or QWEN_API_KEY or pass api_key."
            )
        return self.provider.generate_structured(prompt, **kwargs)


# Alias DashScope -> Qwen
DashScope = Qwen
