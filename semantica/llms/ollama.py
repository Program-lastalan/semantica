"""
Ollama Local LLM Provider

Wrapper for Ollama local model provider (llama3, qwen2.5, deepseek-r1, etc.).
"""

from typing import Any, Dict, Optional, Union

from ..semantic_extract.providers import OllamaProvider
from ..utils.exceptions import ProcessingError
from ..utils.logging import get_logger

logger = get_logger("llms.ollama")


class Ollama:
    """
    Ollama local LLM provider wrapper.
    
    Provides clean interface to locally running Ollama instance for text generation and structured extraction.
    
    Example:
        >>> from semantica.llms import Ollama
        >>> ollama = Ollama(model="qwen2.5:7b")
        >>> response = ollama.generate("分析知识图谱节点")
    """

    def __init__(
        self,
        model: str = "llama3",
        base_url: str = "http://localhost:11434",
        **kwargs
    ):
        """
        Initialize Ollama provider.

        Args:
            model: Model name (e.g. "qwen2.5:7b", "deepseek-r1:8b", "llama3.1")
            base_url: Ollama server base URL (default: "http://localhost:11434")
            **kwargs: Additional provider options
        """
        self.provider = OllamaProvider(model=model, base_url=base_url, **kwargs)
        self.model = model
        self.base_url = base_url

    def is_available(self) -> bool:
        return self.provider.is_available()

    def generate(self, prompt: str, **kwargs) -> str:
        if not self.is_available():
            raise ProcessingError(
                "Ollama provider not available. Make sure Ollama is running at " + self.base_url
            )
        return self.provider.generate(prompt, **kwargs)

    def generate_structured(self, prompt: str, **kwargs) -> Union[Dict[str, Any], list]:
        if not self.is_available():
            raise ProcessingError(
                "Ollama provider not available. Make sure Ollama is running at " + self.base_url
            )
        return self.provider.generate_structured(prompt, **kwargs)
