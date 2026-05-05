import dns.resolver

def get_dns_records(domain):
    records = {}

    try:
        a_records = dns.resolver.resolve(domain, 'A')
        records["A"] = [r.to_text() for r in a_records]
    except:
        records["A"] = None

    try:
        mx_records = dns.resolver.resolve(domain, 'MX')
        records["MX"] = [r.to_text() for r in mx_records]
    except:
        records["MX"] = None

    try:
        txt_records = dns.resolver.resolve(domain, 'TXT')
        records["TXT"] = [r.to_text() for r in txt_records]
    except:
        records["TXT"] = None

    return records
