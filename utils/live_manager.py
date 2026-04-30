#!/usr/bin/env python3
"""
🎯 IMPROVED LIVE DISPLAY MANAGER
Centralized manager to prevent Rich Live display conflicts
"""

from rich.live import Live as RichLive
from rich.console import Console
import threading
import time
from typing import Optional, Any

class LiveDisplayManager:
    """Centralized manager for Rich Live displays"""
    
    _active_live: Optional[RichLive] = None
    _lock = threading.Lock()
    _console = Console()
    
    @classmethod
    def get_live(cls, *args, **kwargs) -> RichLive:
        """Get unique Live instance"""
        with cls._lock:
            if cls._active_live is not None:
                # If there's an active Live, wait for it to finish
                try:
                    cls._active_live.stop()
                except:
                    pass
                cls._active_live = None
            
            cls._active_live = RichLive(*args, **kwargs)
            return cls._active_live
    
    @classmethod
    def clear_live(cls):
        """Clear active Live"""
        with cls._lock:
            if cls._active_live is not None:
                try:
                    cls._active_live.stop()
                except:
                    pass
                cls._active_live = None
    
    @classmethod
    def is_active(cls) -> bool:
        """Check if there is an active Live"""
        return cls._active_live is not None

class SafeLive:
    """Safe wrapper for Rich Live"""
    
    def __init__(self, *args, **kwargs):
        self.args = args
        self.kwargs = kwargs
        self._live = None
    
    def __enter__(self):
        self._live = LiveDisplayManager.get_live(*self.args, **self.kwargs)
        return self._live.__enter__()
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        try:
            if self._live:
                result = self._live.__exit__(exc_type, exc_val, exc_tb)
            return result
        finally:
            LiveDisplayManager.clear_live()

# Alias para compatibilidad
Live = SafeLive
