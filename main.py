#!/usr/bin/env python3
"""
Advanced Network Proxy Tool
Main application entry point
"""

import sys
import os
import logging
from PyQt5.QtWidgets import QApplication, QMessageBox
from PyQt5.QtCore import QSettings, QTranslator, QLocale
from PyQt5.QtGui import QIcon

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gui.main_window import MainWindow
from core.logger import setup_logging
from core.config_manager import ConfigManager


def check_dependencies():
    """Check if all required dependencies are available"""
    missing_deps = []
    
    try:
        import PyQt5
    except ImportError:
        missing_deps.append("PyQt5")
    
    try:
        import aiohttp
    except ImportError:
        missing_deps.append("aiohttp")
    
    try:
        import requests
    except ImportError:
        missing_deps.append("requests")
    
    try:
        import matplotlib
    except ImportError:
        missing_deps.append("matplotlib")
    
    try:
        import psutil
    except ImportError:
        missing_deps.append("psutil")
    
    try:
        import pyqtgraph
    except ImportError:
        missing_deps.append("pyqtgraph")
    
    try:
        import cryptography
    except ImportError:
        missing_deps.append("cryptography")
    
    try:
        import yaml
    except ImportError:
        missing_deps.append("PyYAML")
    
    if missing_deps:
        error_msg = (
            "Missing required dependencies:\n\n"
            + "\n".join(f"• {dep}" for dep in missing_deps)
            + "\n\nPlease install them using:\n"
            "pip install -r requirements.txt"
        )
        return False, error_msg
    
    return True, ""


def setup_application():
    """Setup the QApplication"""
    app = QApplication(sys.argv)
    
    # Set application properties
    app.setApplicationName("Advanced Proxy Tool")
    app.setApplicationVersion("1.0.0")
    app.setOrganizationName("ProxyTool")
    app.setOrganizationDomain("proxytool.local")
    
    # Set application icon (if available)
    try:
        app.setWindowIcon(QIcon("resources/icons/app.ico"))
    except:
        pass  # Icon not available, continue without it
    
    # Setup translation (if needed)
    translator = QTranslator()
    locale = QLocale.system().name()
    try:
        if translator.load(f"resources/translations/app_{locale}.qm"):
            app.installTranslator(translator)
    except:
        pass  # Translation file not available, continue with English
    
    return app


def main():
    """Main application entry point"""
    # Check dependencies first
    deps_ok, error_msg = check_dependencies()
    if not deps_ok:
        print(error_msg, file=sys.stderr)
        if len(sys.argv) > 1 and sys.argv[1] != "--no-gui":
            QMessageBox.critical(None, "Missing Dependencies", error_msg)
        sys.exit(1)
    
    # Setup logging
    try:
        setup_logging()
        logger = logging.getLogger(__name__)
        logger.info("Application starting...")
    except Exception as e:
        print(f"Failed to setup logging: {e}", file=sys.stderr)
        sys.exit(1)
    
    try:
        # Create QApplication
        app = setup_application()
        
        # Load configuration
        try:
            config_manager = ConfigManager()
            logger.info("Configuration loaded successfully")
        except Exception as e:
            logger.error(f"Failed to load configuration: {e}")
            QMessageBox.critical(
                None, 
                "Configuration Error", 
                f"Failed to load application configuration:\n{e}"
            )
            sys.exit(1)
        
        # Create and show main window
        try:
            main_window = MainWindow(config_manager)
            main_window.show()
            logger.info("Main window created successfully")
        except Exception as e:
            logger.error(f"Failed to create main window: {e}")
            QMessageBox.critical(
                None, 
                "Initialization Error", 
                f"Failed to create main window:\n{e}"
            )
            sys.exit(1)
        
        # Check for command line arguments
        if "--minimized" in sys.argv:
            main_window.showMinimized()
        
        if "--start-hidden" in sys.argv:
            main_window.hide()
        
        logger.info("Application started successfully")
        
        # Run application
        exit_code = app.exec_()
        
        # Cleanup
        logger.info(f"Application exiting with code: {exit_code}")
        sys.exit(exit_code)
        
    except KeyboardInterrupt:
        logger.info("Application interrupted by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Unexpected error during startup: {e}")
        if len(sys.argv) > 1 and sys.argv[1] != "--no-gui":
            QMessageBox.critical(
                None, 
                "Startup Error", 
                f"An unexpected error occurred:\n{e}"
            )
        sys.exit(1)


if __name__ == "__main__":
    main()