"""
Zhipu AI / 智谱 GLM Provider

Wrapper for Zhipu AI GLM model provider.
"""

from typing import Any, Dict, Optional, Union

from ..semantic_extract.providers import ZhipuAIProvider
from ..utils.exceptions import ProcessingError
from ..utils.logging import get_logger

logger = get_logger("llms.zhipu")


class ZhipuAI:
    """
    Zhipu AI / 智谱 GLM provider wrapper.
    
    Provides clean interface to Zhipu AI GLM API for text generation and structured extraction.
    
    Example:
        >>> from semantica.llms import ZhipuAI
        >>> zhipu = ZhipuAI(model="glm-4-plus", api_key="your-key")
        >>> response = zhipu.generate("分析实体间的关联")
    """

    def __init__(
        self,
        model: str = "glm-4-plus",
        api_key: Optional[str] = None,
        base_url: str = "https://open.bigmodel.cn/api/paas/v4",
        **kwargs
    ):
        """
        Initialize ZhipuAI provider.

        Args:
            model: Model name (default: "glm-4-plus", "glm-4-flash", "glm-4")
            api_key: Zhipu API key (default: from ZHIPUAI_API_KEY env var)
            base_url: Zhipu base URL
            **kwargs: Additional provider options
        """
        self.provider = ZhipuAIProvider(api_key=api_key, model=model, base_url=base_url, **kwargs)
        self.model = model
        self.api_key = api_key
        self.base_url = base_url

    def is_available(self) -> bool:
        return self.provider.is_available()

    def generate(self, prompt: str, **kwargs) -> str:
        if not self.is_available():
            raise ProcessingError(
                "ZhipuAI provider not available. Set ZHIPUAI_API_KEY or pass api_key."
            )
        return self.provider.generate(prompt, **kwargs)

    def generate_structured(self, prompt: str, **kwargs) -> Union[Dict[str, Any], list]:
        if not self.is_available():
            raise ProcessingError(
                "ZhipuAI provider not available. Set ZHIPUAI_API_KEY or pass api_key."
            )
        return self.provider.generate_structured(prompt, **kwargs)


GLM = ZhipuAI
