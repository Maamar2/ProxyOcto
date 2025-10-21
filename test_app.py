#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test script for the Advanced Proxy Tool
"""

import sys
import os

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test if all modules can be imported"""
    print("Testing imports...")
    
    try:
        from core.logger import setup_logging, get_logger
        print("[+] Core logger module imported successfully")
    except Exception as e:
        print(f"[-] Failed to import core logger: {e}")
        return False
    
    try:
        from core.config_manager import ConfigManager
        print("[+] Core config manager imported successfully")
    except Exception as e:
        print(f"[-] Failed to import core config manager: {e}")
        return False
    
    try:
        from core.proxy_manager import ProxyManager, ProxyType, ProxyStatus
        print("[+] Core proxy manager imported successfully")
    except Exception as e:
        print(f"[-] Failed to import core proxy manager: {e}")
        return False
    
    try:
        from PyQt5.QtWidgets import QApplication
        print("[+] PyQt5 imported successfully")
    except Exception as e:
        print(f"[-] Failed to import PyQt5: {e}")
        return False
    
    try:
        from gui.main_window import MainWindow
        print("[+] Main window GUI imported successfully")
    except Exception as e:
        print(f"[-] Failed to import main window GUI: {e}")
        return False
    
    return True


def test_config_manager():
    """Test configuration manager"""
    print("\nTesting configuration manager...")
    
    try:
        from core.config_manager import ConfigManager
        config = ConfigManager()
        
        # Test settings
        app_name = config.get_setting('app.name')
        print(f"[+] App name: {app_name}")
        
        # Test proxy operations
        proxies = config.get_proxies()
        print(f"[+] Loaded {len(proxies)} proxies")
        
        return True
    except Exception as e:
        print(f"[-] Configuration manager test failed: {e}")
        return False


def test_proxy_manager():
    """Test proxy manager"""
    print("\nTesting proxy manager...")
    
    try:
        from core.config_manager import ConfigManager
        from core.proxy_manager import ProxyManager
        
        config = ConfigManager()
        proxy_manager = ProxyManager(config)
        
        # Test proxy operations
        proxies = proxy_manager.get_all_proxies()
        print(f"[+] Proxy manager loaded {len(proxies)} proxies")
        
        # Test adding a proxy
        proxy_id = proxy_manager.add_proxy(
            name="Test Proxy",
            proxy_type="http",
            host="example.com",
            port=8080
        )
        print(f"[+] Added test proxy with ID: {proxy_id}")
        
        # Test getting proxy
        proxy = proxy_manager.get_proxy(proxy_id)
        if proxy:
            print(f"[+] Retrieved proxy: {proxy.name}")
        
        # Test deleting proxy
        success = proxy_manager.delete_proxy(proxy_id)
        if success:
            print("[+] Deleted test proxy")
        
        return True
    except Exception as e:
        print(f"[-] Proxy manager test failed: {e}")
        return False


def test_gui():
    """Test GUI components (without showing window)"""
    print("\nTesting GUI components...")
    
    try:
        from PyQt5.QtWidgets import QApplication
        from core.config_manager import ConfigManager
        from gui.main_window import MainWindow
        
        # Create QApplication (required for GUI components)
        app = QApplication([])
        
        # Create config manager
        config = ConfigManager()
        
        # Create main window (but don't show it)
        main_window = MainWindow(config)
        print("[+] Main window created successfully")
        
        # Test proxy config dialog
        from gui.proxy_config import ProxyConfigDialog
        dialog = ProxyConfigDialog()
        print("[+] Proxy config dialog created successfully")
        
        # Test traffic stats window
        from gui.traffic_stats import TrafficStatsWindow
        stats_window = TrafficStatsWindow()
        print("[+] Traffic stats window created successfully")
        
        # Clean up
        app.quit()
        
        return True
    except Exception as e:
        print(f"[-] GUI test failed: {e}")
        return False


def main():
    """Run all tests"""
    print("Advanced Proxy Tool - Test Suite")
    print("=" * 40)
    
    tests = [
        test_imports,
        test_config_manager,
        test_proxy_manager,
        test_gui
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"[-] Test {test.__name__} failed with exception: {e}")
    
    print("\n" + "=" * 40)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("[+] All tests passed! The application should work correctly.")
        return 0
    else:
        print("[-] Some tests failed. Please check the errors above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())