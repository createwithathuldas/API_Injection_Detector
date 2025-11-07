def guess_ip_type(ip):
    if not ip:
        return 'unknown'
    if ':' in ip:
        return 'ipv6'
    parts = ip.split('.')
    if parts[0].startswith('10') or parts[0].startswith('192') or parts[0].startswith('172'):
        return 'private'
    return 'public'
