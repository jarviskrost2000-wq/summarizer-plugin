from importlib.metadata import version

from .run import summarizer

__version__ = version("peyro-summarizer-plugin")
__all__ = ["summarizer", "__version__"]