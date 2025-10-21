# Advanced Network Proxy Tool

A comprehensive Python-based proxy management tool with GUI that provides advanced features for managing network traffic through multiple proxies.

## Features

### Core Functionality
- **Multiple Proxy Support**: HTTP, HTTPS, SOCKS4, and SOCKS5 proxies
- **Proxy Chaining**: Create chains with multiple proxies and different routing strategies
- **Traffic Filtering**: Domain-based, application-based, and IP range filtering
- **Bandwidth Monitoring**: Real-time traffic monitoring with detailed statistics
- **Professional GUI**: PyQt5-based interface with multiple views and dashboards

### Advanced Features
- **Proxy Authentication**: Username/password support for secure proxies
- **Health Monitoring**: Automatic proxy health checks with failover support
- **Traffic Routing**: Advanced routing rules based on destination and application
- **Statistics & Logging**: Comprehensive traffic statistics and detailed logging
- **Import/Export**: Easy proxy list management with import/export functionality
- **System Integration**: System tray integration and automatic startup

## Installation

### Prerequisites
- Python 3.8 or higher
- Windows, macOS, or Linux operating system

### Setup Instructions

1. **Clone or download the project**
   ```bash
   cd Advanced-Proxy-Tool
   ```

2. **Create virtual environment**
   ```bash
   python -m venv proxy_tool_env
   
   # Windows
   proxy_tool_env\Scripts\activate
   
   # macOS/Linux
   source proxy_tool_env/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python main.py
   ```

## Usage

### Adding Proxies
1. Click "Add Proxy" in the Proxies tab
2. Fill in proxy details:
   - Name: Descriptive name for the proxy
   - Type: HTTP, HTTPS, SOCKS4, or SOCKS5
   - Host: Proxy server address
   - Port: Proxy server port
   - Authentication: Optional username/password
3. Test the connection and save

### Creating Proxy Chains
1. Go to the Chains tab
2. Click "Add Chain"
3. Select proxies to include in the chain
4. Choose routing strategy:
   - Failover: Use next proxy if current fails
   - Round-robin: Rotate through proxies
   - Load balancing: Distribute traffic based on load

### Setting Up Traffic Rules
1. Navigate to the Rules tab
2. Click "Add Rule"
3. Configure rule parameters:
   - Type: Domain, Application, or IP range
   - Pattern: Match pattern (e.g., *.example.com)
   - Action: Allow, Deny, or Route through proxy
4. Assign to specific proxy chain if needed

### Monitoring Traffic
- **Real-time Bandwidth**: View current upload/download speeds
- **Statistics**: Access detailed traffic statistics and proxy performance
- **Logs**: Review connection logs and troubleshooting information

## Configuration

### Application Settings
Settings are stored in `config/settings.json`:
- Auto-start options
- Theme preferences
- Monitoring intervals
- Network settings

### Proxy Configuration
Proxy settings are stored in `config/proxies.json`:
- Proxy connection details
- Authentication credentials
- Health check settings
- Performance statistics

### Database
Traffic statistics are stored in `data/statistics.db` (SQLite):
- Connection history
- Bandwidth usage
- Performance metrics
- Error logs

## Development

### Project Structure
```
proxy_tool/
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── config/                 # Configuration files
├── core/                   # Core application logic
│   ├── proxy_manager.py    # Proxy management
│   ├── traffic_monitor.py  # Traffic monitoring
│   ├── filter_engine.py    # Traffic filtering
│   └── config_manager.py   # Configuration management
├── gui/                    # GUI components
│   ├── main_window.py      # Main application window
│   ├── proxy_config.py     # Proxy configuration dialog
│   └── traffic_stats.py    # Statistics window
├── data/                   # Data storage
└── resources/              # Application resources
```

### Adding New Features
1. Implement core functionality in `core/` modules
2. Create GUI components in `gui/` modules
3. Update configuration schemas as needed
4. Add appropriate logging and error handling

## Troubleshooting

### Common Issues

**Proxy Connection Fails**
- Check proxy server address and port
- Verify authentication credentials
- Test with different proxy types
- Check firewall settings

**Application Won't Start**
- Verify Python version (3.8+)
- Install all required dependencies
- Check for missing configuration files
- Review log files in `data/logs/`

**Performance Issues**
- Reduce monitoring update intervals
- Disable unused features
- Check system resources
- Review proxy performance statistics

### Log Files
- `data/logs/app.log`: General application logs
- `data/logs/proxy.log`: Proxy-specific logs
- `data/logs/traffic.log`: Traffic monitoring logs

## Security Considerations

- Proxy credentials are stored in configuration files (consider encryption for sensitive environments)
- SSL/TLS certificate validation can be disabled for testing (not recommended for production)
- Network traffic is routed through configured proxies
- Local addresses can be bypassed automatically

## Contributing

1. Fork the repository
2. Create a feature branch
3. Implement changes with appropriate tests
4. Update documentation
5. Submit a pull request

## License

This project is provided as-is for educational and development purposes.

## Support

For issues and questions:
1. Check the log files for error messages
2. Verify proxy configurations
3. Review network connectivity
4. Test with different proxy servers

## Version History

### v1.0.0
- Initial release
- Basic proxy management
- GUI interface
- Traffic monitoring
- Proxy chaining
- Traffic filtering