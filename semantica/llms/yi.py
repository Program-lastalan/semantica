"""
Yi / 零一万物 LLM Provider

Wrapper for 01.AI (Yi) API provider.
"""

from typing import Any, Dict, Optional, Union

from ..semantic_extract.providers import YiProvider
from ..utils.exceptions import ProcessingError
from ..utils.logging import get_logger

logger = get_logger("llms.yi")


class Yi:
    """
    Yi / 零一万物 LLM provider wrapper.
    
    Provides clean interface to 01.AI API for text generation and structured extraction.
    
    Example:
        >>> from semantica.llms import Yi
        >>> yi = Yi(model="yi-lightning", api_key="your-key")
        >>> response = yi.generate("总结核心实体")
    """

    def __init__(
        self,
        model: str = "yi-lightning",
        api_key: Optional[str] = None,
        base_url: str = "https://api.lingyiwanwu.com/v1",
        **kwargs
    ):
        """
        Initialize Yi provider.

        Args:
            model: Model name (default: "yi-lightning", "yi-large")
            api_key: Yi API key (default: from YI_API_KEY env var)
            base_url: Yi base URL
            **kwargs: Additional provider options
        """
        self.provider = YiProvider(api_key=api_key, model=model, base_url=base_url, **kwargs)
        self.model = model
        self.api_key = api_key
        self.base_url = base_url

    def is_available(self) -> bool:
        return self.provider.is_available()

    def generate(self, prompt: str, **kwargs) -> str:
        if not self.is_available():
            raise ProcessingError(
                "Yi provider not available. Set YI_API_KEY or pass api_key."
            )
        return self.provider.generate(prompt, **kwargs)

    def generate_structured(self, prompt: str, **kwargs) -> Union[Dict[str, Any], list]:
        if not self.is_available():
            raise ProcessingError(
                "Yi provider not available. Set YI_API_KEY or pass api_key."
            )
        return self.provider.generate_structured(prompt, **kwargs)
