#!/usr/bin/env python3
"""Extract flow-level features from pcap files. Usage: python extract_features.py input.pcap output.csv"""
import sys, logging
from collections import defaultdict
from scapy.all import rdpcap, IP, TCP, UDP
import pandas as pd, numpy as np

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

FEATURE_COLUMNS = {
    'src_ip': str, 'dst_ip': str, 'src_port': int, 'dst_port': int,
    'protocol': str, 'start_time': float, 'duration': float,
    'pkt_count': int, 'byte_count': int, 'avg_pkt_size': float,
    'pkt_rate': float, 'iat_mean': float, 'iat_std': float,
    'flags_syn': int, 'flags_ack': int, 'flags_fin': int, 'flags_rst': int,
    'flags_psh': int, 'bytes_per_sec': float, 'flow_direction': int,
    'fwd_pkt_count': int, 'bwd_pkt_count': int
}

def extract_flows(pcap_file):
    packets = rdpcap(pcap_file)
    flows = defaultdict(list)
    for pkt in packets:
        if IP in pkt:
            proto = 'TCP' if TCP in pkt else 'UDP' if UDP in pkt else 'OTHER'
            sport = pkt[TCP].sport if TCP in pkt else pkt[UDP].sport if UDP in pkt else 0
            dport = pkt[TCP].dport if TCP in pkt else pkt[UDP].dport if UDP in pkt else 0
            key = (pkt[IP].src, pkt[IP].dst, sport, dport, proto)
            flows[key].append(pkt)
    
    records = []
    for (src, dst, sp, dp, proto), pkts in flows.items():
        times = [float(p.time) for p in pkts]
        sizes = [len(p) for p in pkts]
        iats = np.diff(times) if len(times) > 1 else [0]
        duration = max(times) - min(times) if len(times) > 1 else 0
        
        flags = {'syn':0,'ack':0,'fin':0,'rst':0,'psh':0}
        for p in pkts:
            if TCP in p:
                f = p[TCP].flags
                flags['syn'] += bool(f & 0x02)
                flags['ack'] += bool(f & 0x10)
                flags['fin'] += bool(f & 0x01)
                flags['rst'] += bool(f & 0x04)
                flags['psh'] += bool(f & 0x08)
        
        records.append({
            'src_ip': src, 'dst_ip': dst, 'src_port': sp, 'dst_port': dp,
            'protocol': proto, 'start_time': min(times), 'duration': duration,
            'pkt_count': len(pkts), 'byte_count': sum(sizes),
            'avg_pkt_size': np.mean(sizes), 'pkt_rate': len(pkts)/max(duration,0.001),
            'iat_mean': np.mean(iats), 'iat_std': np.std(iats),
            'flags_syn': flags['syn'], 'flags_ack': flags['ack'],
            'flags_fin': flags['fin'], 'flags_rst': flags['rst'],
            'flags_psh': flags['psh'],
            'bytes_per_sec': sum(sizes)/max(duration,0.001),
            'flow_direction': 1, 'fwd_pkt_count': len(pkts), 'bwd_pkt_count': 0
        })
    return pd.DataFrame(records)

if __name__ == '__main__':
    df = extract_flows(sys.argv[1])
    df.to_csv(sys.argv[2] if len(sys.argv)>2 else 'flows.csv', index=False)
    logger.info(f"Extracted {len(df)} flows")
