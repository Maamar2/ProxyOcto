# Quick Start Guide

## Getting the Advanced Proxy Tool Running in Minutes

### Prerequisites
- Python 3.8 or higher
- Internet connection for installing dependencies

### Step 1: Setup Environment
```bash
# Create virtual environment
python -m venv proxy_tool_env

# Activate virtual environment
# Windows:
proxy_tool_env\Scripts\activate
# macOS/Linux:
source proxy_tool_env/bin/activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
python main.py
```

### Step 4: Test the Installation
```bash
python test_app.py
```

### Adding Your First Proxy
1. Launch the application with `python main.py`
2. Go to the "Proxies" tab
3. Click "Add Proxy"
4. Fill in the details:
   - Name: My First Proxy
   - Type: HTTP (or your proxy type)
   - Host: your-proxy-server.com
   - Port: 8080 (or your proxy port)
   - Authentication: Enable if required
5. Click "Test Connection" to verify
6. Click "Save"

### Basic Usage
- **Enable/Disable**: Use the toolbar button or system tray
- **Test Proxies**: Select a proxy and click "Test Selected" or "Test All"
- **View Statistics**: Go to the "Statistics" tab for traffic data
- **View Logs**: Check the "Logs" tab for connection details

### Troubleshooting

**Application won't start:**
- Ensure Python 3.8+ is installed
- Run `python test_app.py` to check for issues
- Install missing dependencies with `pip install -r requirements.txt`

**Proxy connection fails:**
- Verify proxy server address and port
- Check authentication credentials
- Test with different proxy types
- Check firewall settings

**Missing dependencies error:**
- Run `pip install -r requirements.txt` again
- Ensure virtual environment is activated
- Check Python version compatibility

### Next Steps
- Explore proxy chaining in the "Chains" tab
- Set up traffic rules in the "Rules" tab
- Monitor traffic in the "Statistics" tab
- Check detailed logs for troubleshooting

For detailed documentation, see `README.md`.