#!/usr/bin/env python3
"""
A robust, self-contained custom 'ping' implementation in Python.
Supports both ICMP Echo (via raw sockets, requiring root/CAP_NET_RAW) 
and TCP handshake latency ping (unprivileged fallback or explicit mode).
"""

import argparse
import os
import select
import socket
import struct
import sys
import time
import math
import dns.resolver  # if needed, or standard socket.getaddrinfo


def checksum(source_string):
    """Compute internet checksum for ICMP packet."""
    sum_val = 0
    count_to = (len(source_string) // 2) * 2
    count = 0
    while count < count_to:
        val = source_string[count + 1] * 256 + source_string[count]
        sum_val += val
        sum_val &= 0xFFFFFFFF
        count += 2

    if count_to < len(source_string):
        sum_val += source_string[len(source_string) - 1]
        sum_val &= 0xFFFFFFFF

    sum_val = (sum_val >> 16) + (sum_val & 0xFFFF)
    sum_val += (sum_val >> 16)
    answer = ~sum_val
    answer &= 0xFFFF
    answer = socket.htons(answer)
    return answer


def create_icmp_packet(packet_id, seq_num, size):
    """Create ICMP Echo Request packet."""
    # ICMP header: type (8), code (1), checksum (2), id (2), sequence (2)
    header = struct.pack('bbHHh', 8, 0, 0, packet_id, seq_num)
    
    # Payload
    body_length = max(0, size - len(header))
    # Fill payload with pattern or timestamp
    payload = struct.pack('d', time.time())
    if body_length > len(payload):
        payload += bytes((i & 0xFF) for i in range(body_length - len(payload)))
    else:
        payload = payload[:body_length]
        
    packet = header + payload
    
    # Calculate checksum
    chk = checksum(packet)
    header = struct.pack('bbHHh', 8, 0, chk, packet_id, seq_num)
    return header + payload


def ping_tcp(host, port, timeout):
    """Ping a host using TCP connect latency."""
    start_time = time.perf_counter()
    try:
        # Resolve address
        addr_info = socket.getaddrinfo(host, port, socket.AF_UNSPEC, socket.SOCK_STREAM)
        if not addr_info:
            raise socket.gaierror("Could not resolve host")
        
        family, socktype, proto, canonname, sockaddr = addr_info[0]
        s = socket.socket(family, socktype, proto)
        s.settimeout(timeout)
        
        connect_start = time.perf_counter()
        s.connect(sockaddr)
        connect_end = time.perf_counter()
        s.close()
        
        rtt = (connect_end - connect_start) * 1000.0
        return True, rtt, sockaddr[0]
    except Exception as e:
        return False, str(e), None


def ping_icmp(host, count, timeout, interval, size):
    """Ping a host using ICMP Echo Request (requires raw socket privileges)."""
    try:
        dest_addr = socket.gethostbyname(host)
    except socket.gaierror as e:
        print(f"ping: unknown host {host}: {e}")
        return False

    print(f"PING {host} ({dest_addr}) {size}({size + 28}) bytes of data.")

    packet_id = os.getpid() & 0xFFFF
    sent_count = 0
    received_count = 0
    rtts = []

    try:
        # Create raw ICMP socket
        icmp = socket.getprotobyname("icmp")
        sock = socket.socket(socket.AF_INET, socket.SOCK_RAW, icmp)
    except PermissionError:
        print("ping: ICMP raw sockets require root privileges (or CAP_NET_RAW capability).")
        print("Falling back to TCP ping mode on port 80/443, or run with sudo.")
        return False
    except Exception as e:
        print(f"ping: error creating socket: {e}")
        return False

    try:
        for seq in range(1, count + 1) if count > 0 else iter(int, 1):
            if count > 0 and sent_count >= count:
                break

            packet = create_icmp_packet(packet_id, seq, size)
            sent_time = time.perf_counter()
            
            try:
                sock.sendto(packet, (dest_addr, 1))
                sent_count += 1
            except Exception as e:
                print(f"ping: sendto error: {e}")
                break

            # Wait for reply with timeout
            ready = select.select([sock], [], [], timeout)
            if ready[0]:
                recv_time = time.perf_counter()
                try:
                    packet_data, addr = sock.recvfrom(1024)
                    receive_time = (recv_time - sent_time) * 1000.0
                    
                    # IP header length is usually 20 bytes
                    ip_header_len = (packet_data[0] & 0x0F) * 4
                    icmp_header = packet_data[ip_header_len:ip_header_len+8]
                    
                    if len(icmp_header) >= 8:
                        icmp_type, code, chk, r_id, r_seq = struct.unpack('bbHHh', icmp_header)
                        # Check if it's echo reply (type 0) and matches our id
                        if icmp_type == 0 and r_id == packet_id:
                            # Extract TTL from IP header
                            ttl = packet_data[8]
                            print(f"{len(packet_data) - ip_header_len} bytes from {addr[0]}: icmp_seq={seq} ttl={ttl} time={receive_time:.2f} ms")
                            received_count += 1
                            rtts.append(receive_time)
                        else:
                            # Other ICMP message (e.g. Destination Unreachable)
                            if icmp_type == 3:
                                print(f"From {addr[0]}: Destination Port Unreachable")
                            else:
                                print(f"From {addr[0]}: ICMP type={icmp_type} code={code}")
                except Exception as e:
                    print(f"ping: error receiving: {e}")
            else:
                print(f"Request timeout for icmp_seq {seq}")

            if count == 0 or seq < count:
                time.sleep(max(0, interval - (time.perf_counter() - sent_time)))

    except KeyboardInterrupt:
        pass
    finally:
        sock.close()

    print_statistics(host, dest_addr, sent_count, received_count, rtts)
    return True


def ping_tcp_loop(host, port, count, timeout, interval):
    """Run TCP ping loop."""
    try:
        dest_addr = socket.gethostbyname(host)
    except socket.gaierror as e:
        print(f"ping: unknown host {host}: {e}")
        return

    print(f"TCP PING {host} ({dest_addr}:{port}) port {port}.")

    sent_count = 0
    received_count = 0
    rtts = []

    try:
        for seq in range(1, count + 1) if count > 0 else iter(int, 1):
            if count > 0 and sent_count >= count:
                break

            sent_count += 1
            success, rtt_or_err, resolved_ip = ping_tcp(host, port, timeout)
            
            if success:
                print(f"Connected to {resolved_ip}:{port}: seq={seq} time={rtt_or_err:.2f} ms")
                received_count += 1
                rtts.append(rtt_or_err)
            else:
                print(f"TCP connect to {dest_addr}:{port} failed: {rtt_or_err}")

            if count == 0 or seq < count:
                time.sleep(interval)

    except KeyboardInterrupt:
        pass

    print_statistics(host, dest_addr if 'dest_addr' in locals() else host, sent_count, received_count, rtts)


def print_statistics(host, dest_addr, sent, received, rtts):
    """Print ping statistics."""
    print(f"\n--- {host} ping statistics ---")
    loss_pct = ((sent - received) / sent * 100) if sent > 0 else 0
    print(f"{sent} packets transmitted, {received} received, {loss_pct:.1f}% packet loss")
    
    if rtts:
        min_rtt = min(rtts)
        max_rtt = max(rtts)
        avg_rtt = sum(rtts) / len(rtts)
        # calculate mdev (standard deviation)
        variance = sum((x - avg_rtt) ** 2 for x in rtts) / len(rtts)
        mdev = math.sqrt(variance)
        print(f"rtt min/avg/max/mdev = {min_rtt:.3f}/{avg_rtt:.3f}/{max_rtt:.3f}/{mdev:.3f} ms")


def main():
    parser = argparse.ArgumentParser(description="Custom Ping Utility in Python")
    parser.add_argument("destination", help="Target host or IP address")
    parser.add_argument("-c", "--count", type=int, default=4, help="Number of packets to send (default: 4, 0 for infinite)")
    parser.add_argument("-t", "--timeout", type=float, default=2.0, help="Timeout in seconds (default: 2.0)")
    parser.add_argument("-i", "--interval", type=float, default=1.0, help="Interval between packets in seconds (default: 1.0)")
    parser.add_argument("-s", "--size", type=int, default=56, help="Payload size in bytes (default: 56)")
    parser.add_argument("--tcp", action="store_true", help="Use TCP ping mode instead of ICMP")
    parser.add_argument("-p", "--port", type=int, default=80, help="Port for TCP ping mode (default: 80)")

    args = parser.parse_args()

    if args.tcp:
        ping_tcp_loop(args.destination, args.port, args.count, args.timeout, args.interval)
    else:
        # Try ICMP ping first; if permission denied, ping_icmp handles it and prints notice,
        # or we can automatically fallback to TCP ping.
        success = ping_icmp(args.destination, args.count, args.timeout, args.interval, args.size)
        if not success:
            print("\nRetrying with TCP ping on port 443...")
            ping_tcp_loop(args.destination, 443, args.count, args.timeout, args.interval)


if __name__ == "__main__":
    main()
