# Project Setup Guide

## Directory Structure

Create the following directory structure for the project:

```
proxy_tool/
├── main.py                     # Application entry point
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
├── .gitignore                  # Git ignore file
├── config/                     # Configuration files
│   ├── settings.json          # Application settings
│   ├── proxies.json           # Proxy configurations
│   ├── chains.json            # Proxy chains
│   └── rules.json             # Traffic rules
├── core/                       # Core application logic
│   ├── __init__.py
│   ├── proxy_manager.py       # Proxy management
│   ├── traffic_monitor.py     # Traffic monitoring
│   ├── filter_engine.py       # Traffic filtering
│   ├── chain_engine.py        # Proxy chaining
│   ├── auth_manager.py        # Authentication handling
│   ├── config_manager.py      # Configuration management
│   ├── logger.py              # Logging system
│   └── utils.py               # Utility functions
├── gui/                        # GUI components
│   ├── __init__.py
│   ├── main_window.py         # Main application window
│   ├── proxy_config.py        # Proxy configuration dialog
│   ├── chain_config.py        # Chain configuration dialog
│   ├── rules_editor.py        # Traffic rules editor
│   ├── traffic_stats.py       # Statistics visualization
│   ├── settings_dialog.py     # Settings dialog
│   ├── system_tray.py         # System tray integration
│   └── widgets/               # Custom UI widgets
│       ├── __init__.py
│       ├── proxy_list.py      # Proxy list widget
│       ├── chain_view.py      # Chain visualization
│       ├── stats_graph.py     # Statistics graph
│       └── rule_table.py      # Rules table
├── data/                       # Data storage
│   ├── statistics.db          # SQLite database
│   └── logs/                  # Log files
│       ├── app.log
│       ├── proxy.log
│       └── traffic.log
├── resources/                  # Application resources
│   ├── icons/                 # Application icons
│   │   ├── app.ico
│   │   ├── proxy.png
│   │   ├── chain.png
│   │   └── stats.png
│   ├── styles/                # UI stylesheets
│   │   ├── dark_theme.qss
│   │   └── light_theme.qss
│   └── ui/                    # UI definition files
│       ├── main_window.ui
│       ├── proxy_config.ui
│       └── settings.ui
├── tests/                      # Test files
│   ├── __init__.py
│   ├── test_proxy_manager.py
│   ├── test_traffic_monitor.py
│   ├── test_filter_engine.py
│   └── test_gui.py
└── scripts/                    # Helper scripts
    ├── build.py               # Build script
    ├── package.py             # Packaging script
    └── install.py             # Installation script
```

## Initial Setup Steps

### 1. Create Virtual Environment
```bash
# Create virtual environment
python -m venv proxy_tool_env

# Activate on Windows
proxy_tool_env\Scripts\activate

# Activate on macOS/Linux
source proxy_tool_env/bin/activate
```

### 2. Install Dependencies
Create `requirements.txt` with the following content:

```txt
PyQt5>=5.15.0
PyQtChart>=5.15.0
aiohttp>=3.8.0
requests>=2.28.0
matplotlib>=3.5.0
psutil>=5.9.0
pyqtgraph>=0.13.0
cryptography>=3.4.0
PyYAML>=6.0
```

Install dependencies:
```bash
pip install -r requirements.txt
```

### 3. Initial Configuration Files

#### config/settings.json
```json
{
    "app": {
        "name": "Advanced Proxy Tool",
        "version": "1.0.0",
        "auto_start": false,
        "minimize_to_tray": true,
        "theme": "light",
        "language": "en"
    },
    "proxy": {
        "test_timeout": 10,
        "test_interval": 60,
        "max_retries": 3,
        "default_strategy": "failover"
    },
    "monitoring": {
        "enabled": true,
        "update_interval": 1,
        "history_days": 30,
        "max_log_size": "10MB"
    },
    "network": {
        "system_proxy": true,
        "bypass_local": true,
        "pac_file": ""
    }
}
```

#### config/proxies.json
```json
{
    "proxies": []
}
```

#### config/chains.json
```json
{
    "chains": []
}
```

#### config/rules.json
```json
{
    "rules": []
}
```

### 4. Database Initialization

Create `data/statistics.db` with the following schema:

```sql
-- Proxy statistics
CREATE TABLE IF NOT EXISTS proxy_stats (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    proxy_id TEXT NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    upload_bytes INTEGER DEFAULT 0,
    download_bytes INTEGER DEFAULT 0,
    connections INTEGER DEFAULT 0,
    failed_connections INTEGER DEFAULT 0,
    avg_response_time REAL DEFAULT 0
);

-- Chain statistics
CREATE TABLE IF NOT EXISTS chain_stats (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    chain_id TEXT NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    upload_bytes INTEGER DEFAULT 0,
    download_bytes INTEGER DEFAULT 0,
    connections INTEGER DEFAULT 0,
    failed_connections INTEGER DEFAULT 0
);

-- Traffic logs
CREATE TABLE IF NOT EXISTS traffic_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    source_ip TEXT,
    destination_host TEXT,
    proxy_id TEXT,
    chain_id TEXT,
    bytes_transferred INTEGER,
    status TEXT
);

-- Application settings
CREATE TABLE IF NOT EXISTS app_settings (
    key TEXT PRIMARY KEY,
    value TEXT,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### 5. Git Configuration

Create `.gitignore`:

```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environment
proxy_tool_env/
venv/
env/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Application specific
data/statistics.db
data/logs/*.log
config/local_*.json
*.log
```

### 6. Main Application Entry Point

Create `main.py`:

```python
#!/usr/bin/env python3
"""
Advanced Network Proxy Tool
Main application entry point
"""

import sys
import os
import logging
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QSettings, QTranslator, QLocale
from gui.main_window import MainWindow
from core.logger import setup_logging
from core.config_manager import ConfigManager

def main():
    """Main application entry point"""
    # Setup logging
    setup_logging()
    logger = logging.getLogger(__name__)
    
    try:
        # Create QApplication
        app = QApplication(sys.argv)
        app.setApplicationName("Advanced Proxy Tool")
        app.setApplicationVersion("1.0.0")
        app.setOrganizationName("ProxyTool")
        
        # Load configuration
        config_manager = ConfigManager()
        
        # Setup translation (if needed)
        translator = QTranslator()
        locale = QLocale.system().name()
        if translator.load(f"resources/translations/app_{locale}.qm"):
            app.installTranslator(translator)
        
        # Create and show main window
        main_window = MainWindow(config_manager)
        main_window.show()
        
        logger.info("Application started successfully")
        
        # Run application
        sys.exit(app.exec_())
        
    except Exception as e:
        logger.error(f"Failed to start application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
```

### 7. Build and Run

To run the application during development:
```bash
python main.py
```

To build for distribution (using PyInstaller):
```bash
pip install pyinstaller
pyinstaller --windowed --onefile --icon=resources/icons/app.ico --name="Advanced Proxy Tool" main.py
```

## Development Workflow

1. **Feature Development**: Create feature branches from main
2. **Testing**: Run unit tests before committing
3. **Code Review**: Review changes before merging
4. **Documentation**: Update documentation for new features
5. **Release**: Create tagged releases with changelog

## Next Steps

After setting up the project structure:

1. Implement the core proxy manager
2. Create the basic GUI layout
3. Add proxy configuration functionality
4. Implement traffic monitoring
5. Add advanced features one by one

This setup provides a solid foundation for developing the advanced network proxy tool with all the required features.