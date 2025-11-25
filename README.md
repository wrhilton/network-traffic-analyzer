# Network Traffic Analyzer

A real-time network packet capture and analysis tool with an interactive web dashboard. This tool captures network packets, analyzes protocols, tracks network statistics, and provides visualization of network traffic patterns.

![Network Traffic Analyzer](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## Features

- **Real-time Packet Capture**: Capture and analyze network packets in real-time
- **Protocol Analysis**: Breakdown of TCP, UDP, ICMP, ARP, and other protocols
- **Traffic Visualization**: Interactive charts showing protocol distribution and traffic rates
- **Top Talkers**: Identify the most active source IP addresses
- **Port Analysis**: Track the most commonly used destination ports
- **DNS Monitoring**: View DNS queries in real-time
- **Suspicious Activity Detection**: Identify potential security threats like port scans
- **Web Dashboard**: Modern, responsive web interface for monitoring
- **Statistics Export**: Track packets per second, bytes per second, and more

## Architecture

The application consists of three main components:

1. **Backend (Python/Flask)**: 
   - `packet_analyzer.py`: Core packet capture and analysis engine using Scapy
   - `app.py`: Flask REST API server

2. **Frontend (HTML/CSS/JavaScript)**:
   - Responsive web dashboard
   - Real-time chart updates using Chart.js
   - Clean, modern UI with dark theme

3. **Network Layer**:
   - Uses Scapy for low-level packet capture
   - Supports multiple network interfaces
   - Thread-safe packet processing

## Prerequisites

- Python 3.8 or higher
- Administrator/root privileges (required for packet capture)
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Platform-Specific Requirements

**Linux:**
```bash
sudo apt-get install python3-pip libpcap-dev
```

**macOS:**
```bash
brew install libpcap
```

**Windows:**
- Install [Npcap](https://npcap.com/#download) (WinPcap alternative)
- Run terminal as Administrator

## Installation

1. **Clone the repository:**
```bash
git clone https://github.com/yourusername/network-traffic-analyzer.git
cd network-traffic-analyzer
```

2. **Create a virtual environment (recommended):**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## Usage

### Starting the Application

**Linux/Mac:**
```bash
sudo python app.py
```

**Windows (Run as Administrator):**
```bash
python app.py
```

The web dashboard will be available at: `http://localhost:5000`

### Using the Dashboard

1. **Start Capture**: Click the "Start Capture" button to begin capturing packets
2. **Monitor Traffic**: View real-time statistics, charts, and packet details
3. **Stop Capture**: Click "Stop Capture" to pause packet capture
4. **Reset Stats**: Clear all statistics and start fresh

### API Endpoints

The application provides a REST API:

- `GET /api/status` - Get capture status
- `POST /api/start` - Start packet capture
- `POST /api/stop` - Stop packet capture
- `GET /api/statistics` - Get current statistics
- `GET /api/packets?count=N` - Get recent packets
- `GET /api/dns?count=N` - Get recent DNS queries
- `GET /api/suspicious` - Get suspicious activity log
- `POST /api/reset` - Reset all statistics

## Project Structure

```
network-traffic-analyzer/
├── app.py                      # Flask application entry point
├── src/
│   └── packet_analyzer.py      # Core packet capture and analysis
├── templates/
│   └── index.html              # Web dashboard HTML
├── static/
│   ├── css/
│   │   └── style.css          # Dashboard styling
│   └── js/
│       └── app.js             # Dashboard JavaScript
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Configuration

### Network Interface

By default, the analyzer uses the system's default network interface. To specify an interface:

```python
analyzer = get_analyzer(interface='eth0')  # Linux
analyzer = get_analyzer(interface='en0')   # macOS
```

### Packet History

Adjust the number of packets stored in memory by modifying the `max_packets` parameter:

```python
analyzer = PacketAnalyzer(max_packets=2000)
```

## Security Considerations

- **Root Privileges**: Packet capture requires elevated privileges. Only run on trusted networks.
- **Privacy**: This tool captures network traffic. Ensure compliance with local laws and regulations.
- **Production Use**: This is a monitoring tool. Do not expose the web interface to the internet without proper authentication.

## Troubleshooting

### "Permission denied" error
- Ensure you're running with sudo (Linux/Mac) or as Administrator (Windows)

### "No module named 'scapy'" error
- Install dependencies: `pip install -r requirements.txt`

### No packets captured
- Check network interface name
- Verify you have network activity
- Some VPNs may interfere with packet capture

### High CPU usage
- Reduce packet capture rate or filter specific protocols
- Increase update interval in the dashboard

## Performance

- **Memory Usage**: ~50-100MB for typical usage
- **CPU Usage**: 5-15% on modern systems
- **Packet Processing**: Can handle 1000+ packets/second
- **Dashboard Updates**: Refreshes every 2 seconds

## Technologies Used

- **Backend**: Python, Flask, Scapy
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Visualization**: Chart.js
- **Networking**: Raw socket programming, packet analysis

## Future Enhancements

- [ ] PCAP file export/import
- [ ] Advanced filtering options
- [ ] Geographic IP visualization
- [ ] Machine learning for anomaly detection
- [ ] Multi-interface support
- [ ] Authentication system
- [ ] Alert notifications
- [ ] Database storage for historical analysis

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Scapy library for packet manipulation
- Chart.js for data visualization
- Flask for the web framework

## Contact

For questions or support, please open an issue on GitHub.

---

**Note**: This tool is for educational and legitimate network monitoring purposes only. Always obtain proper authorization before monitoring network traffic.
