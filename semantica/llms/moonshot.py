"""
Moonshot AI / Kimi LLM Provider

Wrapper for Moonshot AI (Kimi) API provider.
"""

from typing import Any, Dict, Optional, Union

from ..semantic_extract.providers import MoonshotProvider
from ..utils.exceptions import ProcessingError
from ..utils.logging import get_logger

logger = get_logger("llms.moonshot")


class Moonshot:
    """
    Moonshot AI / Kimi LLM provider wrapper.
    
    Provides clean interface to Moonshot AI API for text generation and structured extraction.
    
    Example:
        >>> from semantica.llms import Moonshot
        >>> kimi = Moonshot(model="moonshot-v1-8k", api_key="your-key")
        >>> response = kimi.generate("提取实体三元组")
    """

    def __init__(
        self,
        model: str = "moonshot-v1-8k",
        api_key: Optional[str] = None,
        base_url: str = "https://api.moonshot.cn/v1",
        **kwargs
    ):
        """
        Initialize Moonshot provider.

        Args:
            model: Model name (default: "moonshot-v1-8k", "moonshot-v1-32k", "moonshot-v1-128k")
            api_key: Moonshot API key (default: from MOONSHOT_API_KEY env var)
            base_url: Moonshot base URL
            **kwargs: Additional provider options
        """
        self.provider = MoonshotProvider(api_key=api_key, model=model, base_url=base_url, **kwargs)
        self.model = model
        self.api_key = api_key
        self.base_url = base_url

    def is_available(self) -> bool:
        return self.provider.is_available()

    def generate(self, prompt: str, **kwargs) -> str:
        if not self.is_available():
            raise ProcessingError(
                "Moonshot provider not available. Set MOONSHOT_API_KEY or pass api_key."
            )
        return self.provider.generate(prompt, **kwargs)

    def generate_structured(self, prompt: str, **kwargs) -> Union[Dict[str, Any], list]:
        if not self.is_available():
            raise ProcessingError(
                "Moonshot provider not available. Set MOONSHOT_API_KEY or pass api_key."
            )
        return self.provider.generate_structured(prompt, **kwargs)


Kimi = Moonshot
