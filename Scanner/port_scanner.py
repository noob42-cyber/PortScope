lazy import socket
lazy import logging
lazy from pathlib import Path
lazy from concurrent.futures import ThreadPoolExecutor,as_completed 
lazy from validator import service_validator,scope_id_validator
lazy import ipaddress

log_file = Path(__file__).parent/"scan.log"

# Set up logging

logging.basicConfig(level = logging.DEBUG,filename=log_file,format='%(asctime)s -%(levelname)s - %(message)s',filemode= 'a')

# Port Scanner Logic to try to connect through sockets and checking the ip version
def port_scan(ip_adress,port,timeout):
    service = service_validator(port)
    try:
        ip = ipaddress.ip_address(ip_adress)
        if ip.version == 4:
            address_family = socket.AF_INET
            with socket.socket(address_family,socket.SOCK_STREAM) as s:  
                    s.settimeout(timeout)
                    s.connect((ip_adress,port))
        else:
            address_family = socket.AF_INET6
            flowinfo = 0
            scope_id = scope_id_validator(ip_adress)
            with socket.socket(address_family,socket.SOCK_STREAM) as s:
                        s.settimeout(timeout)
                        s.connect((ip_adress,port,flowinfo,scope_id))       
        
        logging.info(f"Port {port} is open")
        return {"port":port,"status":"open","service": service }
    except ConnectionRefusedError:
        logging.warning(f"Port {port} : Connection refused")
        return {"port":port,"status":"closed","service": service}
    except TimeoutError:
        logging.debug(f"Port {port} : Connection time timeout")
        return {"port":port,"status":"timeout","service":service} 
    except OSError as e:
            logging.error(f"Port {port} : OS Error - {e}")
            return {"port":port,"status":"error","service":service}

# ThreadPollExecutor for concurrent trail of connecting to ports

def tcp_scanner_port(ip_address,starting_port,ending_port,workers,timeout):
    results = []
    closed = []
    timeouted = []
    error = []
    with ThreadPoolExecutor(max_workers = workers) as executor:
            futures = [
               executor.submit(port_scan,ip_address,port,timeout)
               for port in range(starting_port,ending_port+1)
           ]
            for future in as_completed(futures):
                ports = future.result() 
                if ports['status'] == "open":
                    results.append(ports)
                elif ports['status'] == "closed":
                    closed.append(ports) 
                elif ports['status'] == "timeout":
                    timeouted.append(ports)
                else:
                    error.append(ports)         
    logging.info("Scanning Completed")
    return results,closed,timeouted,error