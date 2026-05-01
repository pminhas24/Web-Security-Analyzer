# src/scanner.py
import requests
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup
from colorama import Fore, Style
# NOTE: You'll need to install the required external tools (Nmap, Nikto, etc.) 
# and potentially their Python wrappers to use them here.

class WebScanner:
    """Manages crawling, scanning, and vulnerability detection."""
    
    def __init__(self, target_url, limit):
        self.target_url = target_url
        self.limit = limit
        self.links_to_scan = set()
        self.vulnerabilities = []
        self.session = requests.Session()
        self.user_agent = 'Web-Security-Analyzer/1.0' # Good practice

    def crawl(self):
        """Recursively crawls the target domain to find links."""
        
        # Start with the base URL
        self.links_to_scan.add(self.target_url)
        
        # Simple depth-limited crawl (you will expand this)
        crawled_count = 0
        while self.links_to_scan and crawled_count < self.limit:
            current_url = self.links_to_scan.pop()
            crawled_count += 1
            print(f"  {Fore.MAGENTA}[CRAWL] Scanning: {current_url}")
            
            try:
                response = self.session.get(current_url, headers={'User-Agent': self.user_agent}, timeout=5)
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Find all links (<a> tags)
                for link in soup.find_all('a', href=True):
                    href = link['href']
                    full_url = urljoin(self.target_url, href)
                    
                    # Only keep links within the target domain
                    if urlparse(full_url).netloc == urlparse(self.target_url).netloc:
                        # Add link to be scanned later (e.g., forms/params)
                        if full_url not in self.links_to_scan:
                            self.links_to_scan.add(full_url)
                            
            except Exception as e:
                print(f"  {Fore.RED}[ERROR] Crawl error on {current_url}: {e}")

    def scan_vulnerabilities(self):
        """Runs security checks, including XSS, SQLi, and external tool integration."""
        
        # --- 1. Integration with External Tools (e.g., Nikto, Nmap) ---
        print(f"  {Fore.YELLOW}[TOOL] Running Nmap/Nikto (simulated)...")
        # In a real tool, you would use subprocess or a wrapper here:
        # e.g., result = subprocess.run(['nikto', '-h', self.target_url], capture_output=True)
        self.check_external_tool_output("Nmap/Nikto", "High", "Unpatched Web Server")
        
        # --- 2. Internal Checks (e.g., XSS Fuzzing) ---
        print(f"  {Fore.YELLOW}[INTERNAL] Checking for XSS and SQLi on discovered links...")
        for url in list(self.links_to_scan):
            self.check_xss(url)
            self.check_sqli(url)
            self.check_idor(url)

    def check_xss(self, url):
        """Simple XSS check (Needs full implementation using fuzzing payload list)."""
        xss_payload = "<script>alert('XSS')</script>"
        test_url = f"{url}?q={xss_payload}" # Simple example for a GET parameter
        
        try:
            response = self.session.get(test_url)
            # The key for 92% accuracy: CHECK for reflection in the response AND
            # cross-check with results from other tools/methods.
            if xss_payload in response.text:
                self.vulnerabilities.append({
                    "type": "XSS (Cross-Site Scripting)",
                    "url": url,
                    "severity": "High",
                    "details": f"Reflected input found with payload: {xss_payload}",
                    "remediation": "Validate and sanitize all user input before rendering in the HTML."
                })
        except:
            pass # Handle errors silently for this example

    def check_sqli(self, url):
        """Simple SQLi check (Needs full implementation)."""
        sqli_payload = "' OR 1=1 -- "
        test_url = f"{url}?id={sqli_payload}" # Simple example for a GET parameter
        
        try:
            response = self.session.get(test_url)
            # Look for common database error messages in the response
            if "SQL syntax" in response.text or "mysql_fetch" in response.text:
                self.vulnerabilities.append({
                    "type": "SQL Injection",
                    "url": url,
                    "severity": "Critical",
                    "details": f"Database error triggered with payload: {sqli_payload}",
                    "remediation": "Use prepared statements or parameterization for all database queries."
                })
        except:
            pass
            
    def check_idor(self, url):
        """Checks for Insecure Direct Object References (Needs full implementation)."""
        # IDOR often requires testing sequential IDs or unauthorized access attempts.
        # This is a placeholder to show the module's inclusion.
        if "user_id=123" in url and "account" in url:
            self.check_external_tool_output("IDOR", "Medium", "Potential IDOR based on parameter naming.")


    def check_external_tool_output(self, tool_name, severity, details):
        """Placeholder for cross-checking external tool results."""
        # This function would contain the logic for cross-checking, 
        # which is the core of your "92% accuracy" claim.
        
        # If the result passes the cross-check:
        self.vulnerabilities.append({
            "type": f"External Scan Result ({tool_name})",
            "url": self.target_url,
            "severity": severity,
            "details": details,
            "remediation": "Consult the official report from the integrated tool for steps."
        })

    def report_results(self):
        """Displays the user-friendly dashboard with clear remediation steps."""
        if not self.vulnerabilities:
            print(f"{Fore.GREEN}Scan Complete: No major vulnerabilities detected.")
            return

        print(f"\n{Fore.RED}--- VULNERABILITY DASHBOARD ({len(self.vulnerabilities)} found) ---")
        
        for i, vuln in enumerate(self.vulnerabilities):
            severity_color = Fore.RED if vuln['severity'] == 'Critical' else Fore.YELLOW
            
            print(f"\n{Style.BRIGHT}{i+1}. {severity_color}{vuln['type']} ({vuln['severity']}){Style.RESET_ALL}")
            print(f"   {Fore.CYAN}URL: {vuln['url']}")
            print(f"   {Fore.CYAN}Details: {vuln['details']}")
            print(f"   {Fore.MAGENTA}Remediation Steps: {vuln['remediation']}")