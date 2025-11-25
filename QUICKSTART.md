# Quick Start Guide

## Installation & First Run

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

**On Linux/Mac:**
```bash
sudo python app.py
```

**On Windows (as Administrator):**
```bash
python app.py
```

### 3. Access the Dashboard

Open your browser and navigate to:
```
http://localhost:5000
```

### 4. Start Capturing

1. Click the **"Start Capture"** button in the top right
2. Watch as packets are captured and analyzed in real-time
3. Explore the various statistics and visualizations

## What You'll See

### Status Bar
- Current capture status (Running/Stopped)
- Network interface being monitored
- Total packets captured
- Current packet rate (packets per second)

### Protocol Distribution
- Pie chart showing breakdown of protocols (TCP, UDP, ICMP, etc.)

### Traffic Rate Chart
- Line graph showing packets per second over time

### Top Talkers
- List of IP addresses sending the most traffic

### Top Ports
- Most commonly accessed destination ports

### Recent Packets Table
- Real-time list of captured packets with details:
  - Timestamp
  - Protocol
  - Source IP
  - Destination IP
  - Packet size
  - Additional info

### DNS Queries
- All DNS lookups made on your network

### Suspicious Activity
- Alerts for potential security issues (e.g., port scans)

## Common Use Cases

### Network Troubleshooting
1. Start capture
2. Reproduce the issue
3. Analyze the packet flow
4. Identify the problem source

### Security Monitoring
1. Run continuous capture
2. Monitor "Suspicious Activity" section
3. Check for unusual port activity
4. Investigate unexpected connections

### Performance Analysis
1. Capture during normal operations
2. Check traffic rates and patterns
3. Identify bandwidth-heavy sources
4. Optimize network usage

## Tips

- **Higher Packet Rates**: The tool can handle high traffic, but very high rates may slow down the dashboard updates
- **Filtering**: Currently captures all traffic - consider adding filters for specific needs
- **Resource Usage**: Monitor system resources if capturing for extended periods
- **Privacy**: Remember this captures network data - use responsibly

## Stopping

1. Click **"Stop Capture"** to pause
2. Use **"Reset Stats"** to clear all data
3. Press `Ctrl+C` in the terminal to shut down the server

## Need Help?

Check the main README.md for:
- Troubleshooting common issues
- API documentation
- Configuration options
- Advanced features
