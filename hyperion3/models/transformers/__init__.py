"""Transformer-based models."""

# Conditional imports to avoid errors
__all__ = []

try:
    from .patchtst import PatchTST, PatchTSTPredictor, PatchTSTTrainer
    __all__.extend(["PatchTST", "PatchTSTPredictor", "PatchTSTTrainer"])
except ImportError:
    pass

try:
    from .tft import TFTCryptoPredictor
    __all__.append("TFTCryptoPredictor")
except ImportError:
    pass
