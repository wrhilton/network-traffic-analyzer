"""
Flask Web Server for Network Traffic Analyzer
Provides REST API and web interface for packet analysis
"""

from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from packet_analyzer import get_analyzer

app = Flask(__name__)
CORS(app)

# Initialize analyzer
analyzer = get_analyzer()


@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html')


@app.route('/api/start', methods=['POST'])
def start_capture():
    """Start packet capture"""
    try:
        result = analyzer.start_capture()
        return jsonify(result)
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route('/api/stop', methods=['POST'])
def stop_capture():
    """Stop packet capture"""
    try:
        result = analyzer.stop_capture()
        return jsonify(result)
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route('/api/statistics')
def get_statistics():
    """Get current statistics"""
    try:
        stats = analyzer.get_statistics()
        return jsonify(stats)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/packets')
def get_packets():
    """Get recent packets"""
    try:
        count = request.args.get('count', 50, type=int)
        packets = analyzer.get_recent_packets(count)
        return jsonify(packets)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/dns')
def get_dns():
    """Get recent DNS queries"""
    try:
        count = request.args.get('count', 20, type=int)
        dns_queries = analyzer.get_dns_queries(count)
        return jsonify(dns_queries)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/suspicious')
def get_suspicious():
    """Get suspicious activity"""
    try:
        activity = analyzer.get_suspicious_activity()
        return jsonify(activity)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/reset', methods=['POST'])
def reset_stats():
    """Reset all statistics"""
    try:
        result = analyzer.reset_statistics()
        return jsonify(result)
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route('/api/status')
def get_status():
    """Get analyzer status"""
    return jsonify({
        "is_running": analyzer.is_running,
        "interface": analyzer.interface or "default"
    })


if __name__ == '__main__':
    print("=" * 60)
    print("Network Traffic Analyzer Dashboard")
    print("=" * 60)
    print("\nStarting web server on http://localhost:5000")
    print("\nNote: Packet capture requires root/administrator privileges")
    print("Run with: sudo python app.py (Linux/Mac)")
    print("Or run as Administrator (Windows)")
    print("\nPress Ctrl+C to stop")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000, threaded=True)
