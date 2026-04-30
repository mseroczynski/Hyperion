#!/usr/bin/env python3
"""
🚀 HYPERION3 - MAIN ENTRY POINT
Main launcher that redirects to the professional system
Version 3.0 - Professional Modular Architecture
"""

import sys
import os
from pathlib import Path

def main():
    """Main entry point that redirects to the professional system"""
    print("🚀 Starting Hyperion3...")
    print("📍 Redirecting to the professional system...")

    # Import and run the professional system
    try:
        from main_professional import main as professional_main
        professional_main()
    except ImportError as e:
        print(f"❌ Error importing the professional system: {e}")
        print("🔧 Make sure all dependencies are installed:")
        print("   pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()