# src/main.py
import argparse
from scanner import WebScanner
from colorama import Fore, Style, init

init(autoreset=True)

def main():
    """Parses arguments and runs the Web Security Analyzer."""
    parser = argparse.ArgumentParser(
        description=f"{Fore.GREEN}Web Security Analyzer - High Accuracy Vulnerability Scanner"
    )
    parser.add_argument('-t', '--target', required=True, help='The target URL to scan (e.g., https://example.com)')
    parser.add_argument('-l', '--limit', type=int, default=50, help='Maximum number of pages to crawl (default: 50)')
    
    args = parser.parse_args()
    
    print(f"\n{Fore.CYAN}--- Web Security Analyzer Initializing ---")
    print(f"{Fore.YELLOW}Target: {args.target}")
    print(f"{Fore.YELLOW}Crawl Limit: {args.limit}")
    print(f"{Fore.CYAN}------------------------------------------\n")
    
    # Initialize the scanner
    scanner = WebScanner(args.target, args.limit)
    
    # Step 1: Crawl the target
    print(f"{Fore.BLUE}[+] Starting deep crawl...")
    scanner.crawl()
    
    # Step 2: Run external and internal checks
    print(f"{Fore.BLUE}[+] Initiating vulnerability checks (XSS, SQLi, etc.)...")
    scanner.scan_vulnerabilities()
    
    # Step 3: Present Results (The User-Friendly Dashboard part)
    print(f"\n{Fore.GREEN}--- Scan Complete ---")
    scanner.report_results()
    print(f"{Fore.GREEN}---------------------\n")

if __name__ == "__main__":
    main()