// Network Traffic Analyzer Dashboard JavaScript

// Chart instances
let protocolChart = null;
let trafficChart = null;

// Traffic history for time-series chart
const trafficHistory = {
    labels: [],
    packets: [],
    bytes: []
};
const MAX_HISTORY_POINTS = 30;

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    initializeCharts();
    updateStatus();
    
    // Set up event listeners
    document.getElementById('startBtn').addEventListener('click', startCapture);
    document.getElementById('stopBtn').addEventListener('click', stopCapture);
    document.getElementById('resetBtn').addEventListener('click', resetStats);
    
    // Start periodic updates
    setInterval(updateDashboard, 2000); // Update every 2 seconds
});

// Initialize Chart.js charts
function initializeCharts() {
    // Protocol Distribution Chart
    const protocolCtx = document.getElementById('protocolChart').getContext('2d');
    protocolChart = new Chart(protocolCtx, {
        type: 'doughnut',
        data: {
            labels: [],
            datasets: [{
                data: [],
                backgroundColor: [
                    '#60a5fa',
                    '#34d399',
                    '#fbbf24',
                    '#f87171',
                    '#a78bfa'
                ]
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        color: '#cbd5e1',
                        font: {
                            size: 12
                        }
                    }
                }
            }
        }
    });

    // Traffic Rate Chart
    const trafficCtx = document.getElementById('trafficChart').getContext('2d');
    trafficChart = new Chart(trafficCtx, {
        type: 'line',
        data: {
            labels: trafficHistory.labels,
            datasets: [
                {
                    label: 'Packets/sec',
                    data: trafficHistory.packets,
                    borderColor: '#60a5fa',
                    backgroundColor: 'rgba(96, 165, 250, 0.1)',
                    tension: 0.4,
                    fill: true
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        color: '#cbd5e1'
                    },
                    grid: {
                        color: 'rgba(255, 255, 255, 0.1)'
                    }
                },
                x: {
                    ticks: {
                        color: '#cbd5e1',
                        maxTicksLimit: 10
                    },
                    grid: {
                        color: 'rgba(255, 255, 255, 0.1)'
                    }
                }
            },
            plugins: {
                legend: {
                    labels: {
                        color: '#cbd5e1'
                    }
                }
            }
        }
    });
}

// Start packet capture
async function startCapture() {
    try {
        const response = await fetch('/api/start', { method: 'POST' });
        const result = await response.json();
        
        if (result.status === 'success') {
            document.getElementById('startBtn').disabled = true;
            document.getElementById('stopBtn').disabled = false;
            showNotification('Packet capture started', 'success');
        } else {
            showNotification(result.message, 'error');
        }
    } catch (error) {
        showNotification('Error starting capture: ' + error.message, 'error');
    }
}

// Stop packet capture
async function stopCapture() {
    try {
        const response = await fetch('/api/stop', { method: 'POST' });
        const result = await response.json();
        
        if (result.status === 'success') {
            document.getElementById('startBtn').disabled = false;
            document.getElementById('stopBtn').disabled = true;
            showNotification('Packet capture stopped', 'info');
        } else {
            showNotification(result.message, 'error');
        }
    } catch (error) {
        showNotification('Error stopping capture: ' + error.message, 'error');
    }
}

// Reset statistics
async function resetStats() {
    if (!confirm('Are you sure you want to reset all statistics?')) {
        return;
    }
    
    try {
        const response = await fetch('/api/reset', { method: 'POST' });
        const result = await response.json();
        
        if (result.status === 'success') {
            trafficHistory.labels = [];
            trafficHistory.packets = [];
            trafficHistory.bytes = [];
            showNotification('Statistics reset', 'success');
        } else {
            showNotification(result.message, 'error');
        }
    } catch (error) {
        showNotification('Error resetting stats: ' + error.message, 'error');
    }
}

// Update status
async function updateStatus() {
    try {
        const response = await fetch('/api/status');
        const status = await response.json();
        
        const statusElement = document.getElementById('status');
        statusElement.textContent = status.is_running ? 'Running' : 'Stopped';
        statusElement.className = 'status-value ' + (status.is_running ? 'running' : 'stopped');
        
        document.getElementById('interface').textContent = status.interface;
        
        document.getElementById('startBtn').disabled = status.is_running;
        document.getElementById('stopBtn').disabled = !status.is_running;
    } catch (error) {
        console.error('Error updating status:', error);
    }
}

// Update entire dashboard
async function updateDashboard() {
    await updateStatus();
    await updateStatistics();
    await updatePackets();
    await updateDNS();
    await updateSuspicious();
}

// Update statistics and charts
async function updateStatistics() {
    try {
        const response = await fetch('/api/statistics');
        const stats = await response.json();
        
        // Update status bar
        document.getElementById('totalPackets').textContent = stats.total_packets.toLocaleString();
        document.getElementById('packetRate').textContent = stats.packets_per_second.toFixed(2) + ' pps';
        
        // Update protocol chart
        if (stats.protocols && Object.keys(stats.protocols).length > 0) {
            protocolChart.data.labels = Object.keys(stats.protocols);
            protocolChart.data.datasets[0].data = Object.values(stats.protocols);
            protocolChart.update('none');
        }
        
        // Update traffic history
        const now = new Date().toLocaleTimeString();
        trafficHistory.labels.push(now);
        trafficHistory.packets.push(stats.packets_per_second);
        
        if (trafficHistory.labels.length > MAX_HISTORY_POINTS) {
            trafficHistory.labels.shift();
            trafficHistory.packets.shift();
        }
        
        trafficChart.update('none');
        
        // Update top talkers
        updateTopList('topTalkers', stats.top_talkers, ' packets');
        
        // Update top ports
        updateTopList('topPorts', stats.top_ports, ' packets');
        
    } catch (error) {
        console.error('Error updating statistics:', error);
    }
}

// Update packets table
async function updatePackets() {
    try {
        const response = await fetch('/api/packets?count=20');
        const packets = await response.json();
        
        const tbody = document.getElementById('packetsBody');
        
        if (packets.length === 0) {
            tbody.innerHTML = '<tr><td colspan="6" class="no-data">No packets captured yet</td></tr>';
            return;
        }
        
        tbody.innerHTML = packets.reverse().map(packet => `
            <tr>
                <td>${packet.timestamp}</td>
                <td class="protocol-${packet.protocol.toLowerCase()}">${packet.protocol}</td>
                <td>${packet.src}</td>
                <td>${packet.dst}</td>
                <td>${packet.size} B</td>
                <td>${packet.info}</td>
            </tr>
        `).join('');
        
    } catch (error) {
        console.error('Error updating packets:', error);
    }
}

// Update DNS queries table
async function updateDNS() {
    try {
        const response = await fetch('/api/dns?count=15');
        const queries = await response.json();
        
        const tbody = document.getElementById('dnsBody');
        
        if (queries.length === 0) {
            tbody.innerHTML = '<tr><td colspan="3" class="no-data">No DNS queries captured yet</td></tr>';
            return;
        }
        
        tbody.innerHTML = queries.reverse().map(query => `
            <tr>
                <td>${query.timestamp}</td>
                <td>${query.src}</td>
                <td>${query.query}</td>
            </tr>
        `).join('');
        
    } catch (error) {
        console.error('Error updating DNS:', error);
    }
}

// Update suspicious activity
async function updateSuspicious() {
    try {
        const response = await fetch('/api/suspicious');
        const activities = await response.json();
        
        const container = document.getElementById('suspiciousActivity');
        
        if (activities.length === 0) {
            container.innerHTML = '<p class="no-data">No suspicious activity detected</p>';
            return;
        }
        
        container.innerHTML = activities.reverse().map(activity => `
            <div class="list-item">
                <div>
                    <strong>${activity.type}</strong><br>
                    <small>${activity.timestamp}</small>
                </div>
                <div class="list-value">${activity.source}</div>
            </div>
        `).join('');
        
    } catch (error) {
        console.error('Error updating suspicious activity:', error);
    }
}

// Update top lists (talkers/ports)
function updateTopList(elementId, data, suffix) {
    const container = document.getElementById(elementId);
    
    if (!data || Object.keys(data).length === 0) {
        container.innerHTML = '<p class="no-data">No data available</p>';
        return;
    }
    
    container.innerHTML = Object.entries(data).slice(0, 10).map(([key, value]) => `
        <div class="list-item">
            <span class="list-key">${key}</span>
            <span class="list-value">${value.toLocaleString()}${suffix}</span>
        </div>
    `).join('');
}

// Show notification (simple alert for now)
function showNotification(message, type) {
    const colors = {
        success: '#10b981',
        error: '#ef4444',
        info: '#3b82f6'
    };
    
    console.log(`[${type.toUpperCase()}] ${message}`);
    // Could be enhanced with a toast notification library
}

// Format bytes
function formatBytes(bytes) {
    if (bytes === 0) return '0 B';
    const k = 1024;
    const sizes = ['B', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
}
