document.addEventListener('DOMContentLoaded', () => {
    // Tab Switching Logic
    const navLinks = document.querySelectorAll('.nav-link');
    const sections = document.querySelectorAll('.content-section');

    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const target = link.getAttribute('data-target');
            
            navLinks.forEach(l => l.classList.remove('active'));
            link.classList.add('active');

            sections.forEach(sec => {
                sec.classList.add('hidden');
                if (sec.id === target) sec.classList.remove('hidden');
            });
        });
    });

    // Chart.js Configuration
    Chart.defaults.color = '#94a3b8';
    Chart.defaults.font.family = "'Inter', sans-serif";

    // 1. Traffic Overview Chart
    const ctxTraffic = document.getElementById('trafficChart').getContext('2d');
    const trafficChart = new Chart(ctxTraffic, {
        type: 'line',
        data: {
            labels: Array.from({length: 12}, (_, i) => `${i*5}s`),
            datasets: [{
                label: 'Packets/sec',
                data: [450, 520, 480, 610, 590, 720, 680, 810, 750, 890, 820, 950],
                borderColor: '#10b981',
                backgroundColor: 'rgba(16, 185, 129, 0.1)',
                fill: true,
                tension: 0.4,
                borderWidth: 2,
                pointRadius: 0
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                y: { grid: { color: 'rgba(255, 255, 255, 0.05)' } },
                x: { grid: { display: false } }
            }
        }
    });

    // 2. Threat Distribution Chart
    const ctxThreats = document.getElementById('threatChart').getContext('2d');
    new Chart(ctxThreats, {
        type: 'doughnut',
        data: {
            labels: ['Normal', 'DDoS', 'Port Scan', 'Botnet'],
            datasets: [{
                data: [85, 8, 5, 2],
                backgroundColor: ['#10b981', '#e11d48', '#3b82f6', '#f59e0b'],
                borderWidth: 0,
                hoverOffset: 10
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: '70%',
            plugins: {
                legend: { position: 'bottom', labels: { padding: 20, usePointStyle: true } }
            }
        }
    });

    // Simulated Real-time Traffic Feed
    const trafficBody = document.getElementById('traffic-body');
    const IPs = ['192.168.1.105', '10.0.0.12', '172.16.254.1', '192.168.1.1', '8.8.8.8'];
    const Protocols = ['TCP', 'UDP', 'HTTP', 'HTTPS', 'ICMP'];
    const Threats = ['Benign', 'Suspicious', 'Critical'];

    function addTrafficRow() {
        const row = document.createElement('tr');
        const src = IPs[Math.floor(Math.random() * IPs.length)];
        const proto = Protocols[Math.floor(Math.random() * Protocols.length)];
        const threatIndex = Math.random() > 0.9 ? (Math.random() > 0.7 ? 2 : 1) : 0;
        const threat = Threats[threatIndex];
        const statusClass = threat === 'Benign' ? 'badge-success' : 'badge-danger';
        
        row.innerHTML = `
            <td>${new Date().toLocaleTimeString()}</td>
            <td>${src}</td>
            <td>${proto}</td>
            <td>${(Math.random() * 1000).toFixed(0)} KB</td>
            <td><span class="badge ${statusClass}">${threat}</span></td>
        `;
        
        trafficBody.prepend(row);
        if (trafficBody.children.length > 8) trafficBody.removeChild(trafficBody.lastChild);
    }

    setInterval(addTrafficRow, 3000);
});

// File Upload Simulation
function handleFileUpload(event) {
    const file = event.target.files[0];
    const status = document.getElementById('upload-status');
    
    if (file) {
        status.innerHTML = `<span class="pulse-rose" style="color: var(--accent-emerald)">Analyzing ${file.name}...</span>`;
        setTimeout(() => {
            status.innerHTML = `<span style="color: var(--accent-emerald)">✓ Analysis Complete: No significant threats found.</span>`;
        }, 2000);
    }
}
