"""
Network Packet Analyzer
Captures and analyzes network traffic in real-time
"""

import threading
import time
from collections import defaultdict, deque
from datetime import datetime
import json

try:
    from scapy.all import sniff, IP, TCP, UDP, ICMP, ARP, DNS, DNSQR
except ImportError:
    print("Scapy not installed. Run: pip install scapy")
    exit(1)


class PacketAnalyzer:
    """Main packet analyzer class for capturing and analyzing network traffic"""
    
    def __init__(self, interface=None, max_packets=1000):
        self.interface = interface
        self.max_packets = max_packets
        self.packets = deque(maxlen=max_packets)
        self.statistics = defaultdict(int)
        self.protocol_stats = defaultdict(int)
        self.top_talkers = defaultdict(int)
        self.port_stats = defaultdict(int)
        self.dns_queries = deque(maxlen=100)
        self.suspicious_activity = deque(maxlen=50)
        self.is_running = False
        self.capture_thread = None
        self.start_time = None
        self.lock = threading.Lock()
        
    def start_capture(self):
        """Start packet capture in a separate thread"""
        if self.is_running:
            return {"status": "error", "message": "Capture already running"}
        
        self.is_running = True
        self.start_time = datetime.now()
        self.capture_thread = threading.Thread(target=self._capture_packets, daemon=True)
        self.capture_thread.start()
        return {"status": "success", "message": "Packet capture started"}
    
    def stop_capture(self):
        """Stop packet capture"""
        self.is_running = False
        if self.capture_thread:
            self.capture_thread.join(timeout=2)
        return {"status": "success", "message": "Packet capture stopped"}
    
    def _capture_packets(self):
        """Internal method to capture packets"""
        try:
            sniff(
                iface=self.interface,
                prn=self._process_packet,
                store=False,
                stop_filter=lambda x: not self.is_running
            )
        except Exception as e:
            print(f"Capture error: {e}")
            self.is_running = False
    
    def _process_packet(self, packet):
        """Process each captured packet"""
        with self.lock:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
            
            packet_info = {
                "timestamp": timestamp,
                "size": len(packet),
                "protocol": "Unknown",
                "src": "N/A",
                "dst": "N/A",
                "info": ""
            }
            
            # Update statistics
            self.statistics["total_packets"] += 1
            self.statistics["total_bytes"] += len(packet)
            
            # IP Layer Analysis
            if IP in packet:
                packet_info["src"] = packet[IP].src
                packet_info["dst"] = packet[IP].dst
                
                # Track top talkers
                self.top_talkers[packet[IP].src] += 1
                
                # Protocol specific analysis
                if TCP in packet:
                    packet_info["protocol"] = "TCP"
                    packet_info["info"] = f"Port {packet[TCP].sport} → {packet[TCP].dport}"
                    self.protocol_stats["TCP"] += 1
                    self.port_stats[packet[TCP].dport] += 1
                    
                    # Detect suspicious activity
                    if packet[TCP].flags == "S":  # SYN flag
                        self.statistics["syn_packets"] += 1
                        # Potential port scan detection
                        if self.statistics["syn_packets"] > 100:
                            self._log_suspicious("Possible port scan detected", packet_info["src"])
                    
                elif UDP in packet:
                    packet_info["protocol"] = "UDP"
                    packet_info["info"] = f"Port {packet[UDP].sport} → {packet[UDP].dport}"
                    self.protocol_stats["UDP"] += 1
                    self.port_stats[packet[UDP].dport] += 1
                    
                elif ICMP in packet:
                    packet_info["protocol"] = "ICMP"
                    packet_info["info"] = f"Type {packet[ICMP].type}"
                    self.protocol_stats["ICMP"] += 1
                
                # DNS Analysis
                if packet.haslayer(DNS) and packet.haslayer(DNSQR):
                    query = packet[DNSQR].qname.decode('utf-8', errors='ignore')
                    self.dns_queries.append({
                        "timestamp": timestamp,
                        "query": query,
                        "src": packet[IP].src
                    })
                    packet_info["info"] += f" | DNS Query: {query}"
            
            # ARP Analysis
            elif ARP in packet:
                packet_info["protocol"] = "ARP"
                packet_info["src"] = packet[ARP].psrc
                packet_info["dst"] = packet[ARP].pdst
                packet_info["info"] = f"Who has {packet[ARP].pdst}?"
                self.protocol_stats["ARP"] += 1
            
            # Store packet info
            self.packets.append(packet_info)
    
    def _log_suspicious(self, activity_type, source):
        """Log suspicious network activity"""
        self.suspicious_activity.append({
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "type": activity_type,
            "source": source
        })
    
    def get_statistics(self):
        """Get current network statistics"""
        with self.lock:
            # Calculate rates
            if self.start_time:
                elapsed = (datetime.now() - self.start_time).total_seconds()
                pps = self.statistics["total_packets"] / elapsed if elapsed > 0 else 0
                bps = self.statistics["total_bytes"] / elapsed if elapsed > 0 else 0
            else:
                pps = bps = 0
            
            return {
                "total_packets": self.statistics["total_packets"],
                "total_bytes": self.statistics["total_bytes"],
                "packets_per_second": round(pps, 2),
                "bytes_per_second": round(bps, 2),
                "protocols": dict(self.protocol_stats),
                "top_talkers": dict(sorted(
                    self.top_talkers.items(), 
                    key=lambda x: x[1], 
                    reverse=True
                )[:10]),
                "top_ports": dict(sorted(
                    self.port_stats.items(), 
                    key=lambda x: x[1], 
                    reverse=True
                )[:10]),
                "is_running": self.is_running
            }
    
    def get_recent_packets(self, count=50):
        """Get most recent packets"""
        with self.lock:
            return list(self.packets)[-count:]
    
    def get_dns_queries(self, count=20):
        """Get recent DNS queries"""
        with self.lock:
            return list(self.dns_queries)[-count:]
    
    def get_suspicious_activity(self):
        """Get suspicious activity log"""
        with self.lock:
            return list(self.suspicious_activity)
    
    def reset_statistics(self):
        """Reset all statistics"""
        with self.lock:
            self.packets.clear()
            self.statistics.clear()
            self.protocol_stats.clear()
            self.top_talkers.clear()
            self.port_stats.clear()
            self.dns_queries.clear()
            self.suspicious_activity.clear()
            self.start_time = datetime.now() if self.is_running else None
        return {"status": "success", "message": "Statistics reset"}


# Singleton instance
_analyzer = None

def get_analyzer(interface=None):
    """Get or create analyzer instance"""
    global _analyzer
    if _analyzer is None:
        _analyzer = PacketAnalyzer(interface=interface)
    return _analyzer
