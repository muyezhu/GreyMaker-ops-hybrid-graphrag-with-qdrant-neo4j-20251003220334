#!/usr/bin/env python3
"""
Launch script for the Marketing Intelligence Demo Interface.
"""

import sys
import os
import subprocess
import time
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))


def check_dependencies():
    """Check if required dependencies are installed."""
    required_packages = [
        'streamlit',
        'plotly',
        'pandas',
        'numpy'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"Missing packages: {', '.join(missing_packages)}")
        print("Installing missing packages...")
        
        for package in missing_packages:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        
        print("Dependencies installed successfully!")
        time.sleep(1)


def launch_demo():
    """Launch the Streamlit demo interface."""
    print("\n" + "="*60)
    print("🚀 Marketing Intelligence Dashboard")
    print("="*60)
    print("\nStarting the demo interface...")
    print("The browser should open automatically.")
    print("If not, navigate to: http://localhost:8501")
    print("\nPress Ctrl+C to stop the server.\n")
    print("="*60 + "\n")
    
    # Path to the demo interface
    demo_path = project_root / "graphrag" / "ui" / "demo_interface.py"
    
    # Launch Streamlit
    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run",
            str(demo_path),
            "--server.port", "8501",
            "--server.address", "localhost",
            "--browser.gatherUsageStats", "false"
        ])
    except KeyboardInterrupt:
        print("\n\nShutting down the demo interface...")
        print("Thank you for using Marketing Intelligence Dashboard!")
    except Exception as e:
        print(f"Error launching demo: {e}")
        sys.exit(1)


def main():
    """Main entry point."""
    try:
        # Check and install dependencies if needed
        check_dependencies()
        
        # Launch the demo
        launch_demo()
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()