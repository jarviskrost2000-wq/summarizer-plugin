from importlib.metadata import version

from .run import summarizer

__version__ = version("peyro_summarizer_plugin")
__all__ = ["summarizer", "__version__"]