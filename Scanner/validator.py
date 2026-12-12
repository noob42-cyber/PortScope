lazy import ipaddress
lazy import socket

def ip_validator(ip_address):
    try:
        if ipaddress.ip_address(ip_address):
            return True
    except ValueError:
        return "Invalid IP"

def port_validator(starting_port,ending_port):
    try:
        if (starting_port < 0) or (ending_port < 0 ) or (starting_port > ending_port) or (starting_port < 0) or (ending_port > 65535) :
            return "Invalid Ports"
        else:
            return True
    except TypeError:
        return "Invalid Ports"

def time_validator(timeout):
    try:
        if timeout <= 0.0:
            return "Invalid Timeout"
        else:
            return True
    except TypeError:
        return "Invalid timeout"

def worker_validator(workers):
    try:
        if workers <= 0:
            return "Invalid no.of workers"
        else:
            return True
    except TypeError:
        return "Invalid no.of workers"

def service_validator(port):
    try:
        service = socket.getservbyport(port,"tcp")
        return service
    except OSError:
        return "Unknown"

def scope_id_validator(ip_address):
    ip = ipaddress.ip_address(ip_address)
    if ip.version == 6:
        scope_id = ip.scope_id
        id = int(scope_id)
        if scope_id == None:
            return 0
        elif id < 0:
            raise ValueError
        else:    
            try:
                return id
            except ValueError:
                try:
                    return socket.if_nametoindex(scope_id)
                except OSError:
                    raise OSError
    else:
        pass