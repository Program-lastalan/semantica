"""
SiliconFlow / 硅基流动 LLM Provider

Wrapper for SiliconFlow API provider (hosting DeepSeek-V3, DeepSeek-R1, Qwen2.5, BGE, etc.).
"""

from typing import Any, Dict, Optional, Union

from ..semantic_extract.providers import SiliconFlowProvider
from ..utils.exceptions import ProcessingError
from ..utils.logging import get_logger

logger = get_logger("llms.siliconflow")


class SiliconFlow:
    """
    SiliconFlow / 硅基流动 LLM provider wrapper.
    
    Provides high-speed inference for open-source models (DeepSeek, Qwen, GLM, etc.) hosted on SiliconFlow.
    
    Example:
        >>> from semantica.llms import SiliconFlow
        >>> sf = SiliconFlow(model="deepseek-ai/DeepSeek-V3", api_key="your-key")
        >>> response = sf.generate("从以下文本中提取事件")
    """

    def __init__(
        self,
        model: str = "deepseek-ai/DeepSeek-V3",
        api_key: Optional[str] = None,
        base_url: str = "https://api.siliconflow.cn/v1",
        **kwargs
    ):
        """
        Initialize SiliconFlow provider.

        Args:
            model: Model name (default: "deepseek-ai/DeepSeek-V3", e.g. "deepseek-ai/DeepSeek-R1", "Qwen/Qwen2.5-72B-Instruct")
            api_key: SiliconFlow API key (default: from SILICONFLOW_API_KEY env var)
            base_url: SiliconFlow base URL
            **kwargs: Additional provider options
        """
        self.provider = SiliconFlowProvider(api_key=api_key, model=model, base_url=base_url, **kwargs)
        self.model = model
        self.api_key = api_key
        self.base_url = base_url

    def is_available(self) -> bool:
        return self.provider.is_available()

    def generate(self, prompt: str, **kwargs) -> str:
        if not self.is_available():
            raise ProcessingError(
                "SiliconFlow provider not available. Set SILICONFLOW_API_KEY or pass api_key."
            )
        return self.provider.generate(prompt, **kwargs)

    def generate_structured(self, prompt: str, **kwargs) -> Union[Dict[str, Any], list]:
        if not self.is_available():
            raise ProcessingError(
                "SiliconFlow provider not available. Set SILICONFLOW_API_KEY or pass api_key."
            )
        return self.provider.generate_structured(prompt, **kwargs)
