"""
DeepSeek LLM Provider

Wrapper for DeepSeek API provider (deepseek-chat / deepseek-reasoner).
"""

from typing import Any, Dict, Optional, Union

from ..semantic_extract.providers import DeepSeekProvider
from ..utils.exceptions import ProcessingError
from ..utils.logging import get_logger

logger = get_logger("llms.deepseek")


class DeepSeek:
    """
    DeepSeek LLM provider wrapper.
    
    Provides clean interface to DeepSeek API for text generation and structured extraction.
    
    Example:
        >>> from semantica.llms import DeepSeek
        >>> ds = DeepSeek(model="deepseek-chat", api_key="your-key")
        >>> response = ds.generate("什么是知识图谱？")
    """

    def __init__(
        self,
        model: str = "deepseek-chat",
        api_key: Optional[str] = None,
        base_url: str = "https://api.deepseek.com",
        **kwargs
    ):
        """
        Initialize DeepSeek provider.

        Args:
            model: Model name (default: "deepseek-chat", also supports "deepseek-reasoner")
            api_key: DeepSeek API key (default: from DEEPSEEK_API_KEY env var)
            base_url: Base URL for DeepSeek API (default: "https://api.deepseek.com")
            **kwargs: Additional provider options
        """
        self.provider = DeepSeekProvider(api_key=api_key, model=model, base_url=base_url, **kwargs)
        self.model = model
        self.api_key = api_key
        self.base_url = base_url

    def is_available(self) -> bool:
        """Check if DeepSeek provider is available."""
        return self.provider.is_available()

    def generate(self, prompt: str, **kwargs) -> str:
        """
        Generate text from prompt.

        Args:
            prompt: Input prompt text
            **kwargs: Generation options (temperature, max_tokens, etc.)

        Returns:
            Generated text response
        """
        if not self.is_available():
            raise ProcessingError(
                "DeepSeek provider not available. Set DEEPSEEK_API_KEY or pass api_key."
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
                "DeepSeek provider not available. Set DEEPSEEK_API_KEY or pass api_key."
            )
        return self.provider.generate_structured(prompt, **kwargs)
