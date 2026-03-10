import concurrent.futures
import sys
import time

class AuthTester:
    def __init__(self, target, port, protocol_module, users, passwords, threads, timeout):
        self.target = target
        self.port = port
        self.protocol_module = protocol_module
        self.users = users
        self.passwords = passwords
        self.threads = threads
        self.timeout = timeout
        
        self.found = False
        self.tester = self.protocol_module.Tester(self.target, self.port, self.timeout)

    def load_wordlist(self, filepath):
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                return [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            print(f"[-] Error: Wordlist '{filepath}' not found.")
            sys.exit(1)

    def test_credential(self, user, password):
        if self.found:
            return  # Stop if already found a working credential
            
        success, message = self.tester.test_auth(user, password)
        
        if success:
            self.found = True
            print(f"\n[+] SUCCESS! target={self.target}:{self.port} | user='{user}' | pass='{password}'")
        else:
            # Only print failed attempts if we haven't found a success yet
            if not self.found:
                # Optionally print a verbose message, keeping it clean for now
                sys.stdout.write(f"\r[-] Trying user='{user}' pass='{password}'... Failed    ")
                sys.stdout.flush()

    def run(self):
        print(f"[*] Starting attack on {self.target}:{self.port}")
        print(f"[*] Loading wordlists...")
        
        user_list = [self.users] if not self.users.endswith('.txt') else self.load_wordlist(self.users)
        pass_list = [self.passwords] if not self.passwords.endswith('.txt') else self.load_wordlist(self.passwords)
        
        print(f"[*] Loaded {len(user_list)} users and {len(pass_list)} passwords.")
        print(f"[*] Total combinations: {len(user_list) * len(pass_list)}")
        print(f"[*] Threads: {self.threads}")
        print("-" * 50)
        
        start_time = time.time()
        
        # Generator for all combinations
        combinations = ((u, p) for u in user_list for p in pass_list)

        try:
            with concurrent.futures.ThreadPoolExecutor(max_workers=self.threads) as executor:
                # Submit all tasks
                futures = [executor.submit(self.test_credential, u, p) for u, p in combinations]
                
                # Wait for them to complete or for self.found to be set
                for future in concurrent.futures.as_completed(futures):
                    if self.found:
                        # Cancel remaining tasks (some might still execute depending on python version)
                        for f in futures:
                            f.cancel()
                        break
                        
        except KeyboardInterrupt:
            print("\n[!] Attack interrupted by user. Shutting down threads...")
            sys.exit(0)
            
        print("\n" + "-" * 50)
        elapsed = time.time() - start_time
        if self.found:
            print(f"[*] Finished successfully in {elapsed:.2f} seconds.")
        else:
            print(f"[-] Attack finished in {elapsed:.2f} seconds. No valid credentials found.")
