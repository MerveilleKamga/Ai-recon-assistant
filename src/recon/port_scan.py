import socket

def scan_ports(domain, ports=[80, 443, 21, 22, 25, 3306]):
    results = {}

    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)

        try:
            s.connect((domain, port))
            results[port] = "open"
        except:
            results[port] = "closed"

        s.close()

    return results
