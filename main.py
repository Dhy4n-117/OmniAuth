import argparse
import sys
from core.engine import AuthTester

def print_banner():
    # Simple, clean banner avoiding complex ASCII dependencies
    banner = """
    ===================================================
      OmniAuth - Protocol Authentication Tester v1.0
    ===================================================
    [!] DISCLAIMER: Strictly for educational purposes
        and authorized testing. The author assumes no
        liability for misuse.
    ===================================================
    """
    print(banner)

def get_protocol_module(protocol_name):
    if protocol_name.lower() == 'ssh':
        from modules import ssh_tester
        return ssh_tester
    elif protocol_name.lower() == 'ftp':
        from modules import ftp_tester
        return ftp_tester
    else:
        print(f"[-] Error: Protocol '{protocol_name}' is not supported yet.")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="OmniAuth - A clean, fast protocol authentication tester safely built for portfolio demonstration.")
    
    # Required Arguments
    parser.add_argument("-t", "--target", required=True, help="Target IP or hostname")
    parser.add_argument("-P", "--protocol", required=True, choices=['ssh', 'ftp'], help="Protocol to test (ssh, ftp)")
    parser.add_argument("-u", "--users", required=True, help="Single username or path to user wordlist")
    parser.add_argument("-p", "--passwords", required=True, help="Single password or path to password wordlist")
    
    # Optional Arguments
    parser.add_argument("--port", type=int, help="Target port (defaults to standard protocol port)")
    parser.add_argument("--threads", type=int, default=5, help="Number of concurrent threads (default: 5)")
    parser.add_argument("--timeout", type=int, default=5, help="Connection timeout in seconds (default: 5)")

    args = parser.parse_args()
    
    # Default ports
    if not args.port:
        if args.protocol == 'ssh':
            args.port = 22
        elif args.protocol == 'ftp':
            args.port = 21

    print_banner()
    
    protocol_module = get_protocol_module(args.protocol)
    
    tester = AuthTester(
        target=args.target,
        port=args.port,
        protocol_module=protocol_module,
        users=args.users,
        passwords=args.passwords,
        threads=args.threads,
        timeout=args.timeout
    )
    
    tester.run()

if __name__ == "__main__":
    main()
