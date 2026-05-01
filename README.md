# Web Security Analyzer

A Python-based automated web vulnerability scanner that crawls target web applications and detects common security vulnerabilities including Cross-Site Scripting (XSS), SQL Injection (SQLi), and Insecure Direct Object References (IDOR). Designed as a lightweight, extensible tool for security assessments and educational purposes.

---

## Description

**Stop manually probing endpoints — let Web Security Analyzer crawl, fuzz, and report web vulnerabilities in a single command.**

Web Security Analyzer is a command-line tool that automates the reconnaissance and vulnerability-testing phases of a web security audit. Given a target URL, it recursively crawls the domain, builds a map of reachable pages, and then probes each discovered endpoint for a set of well-known vulnerability classes. Results are presented in a color-coded terminal dashboard with severity ratings and remediation guidance.

> **Disclaimer:** This tool is intended for use only on systems you own or have explicit written permission to test. Unauthorized scanning is illegal and unethical.

---

## Features

- **Automated domain crawling** — recursively discovers internal links up to a configurable page limit
- **XSS detection** — injects a reflected payload and checks if it appears unescaped in the response
- **SQL Injection detection** — fuzzes URL parameters and identifies database error leakage
- **IDOR detection** — flags URL patterns that suggest insecure direct object references
- **External tool integration hooks** — architecture supports cross-checking findings with tools like Nmap and Nikto
- **Color-coded vulnerability dashboard** — severity-based output (CRITICAL / HIGH / MEDIUM) with per-finding remediation steps
- **Configurable crawl depth** — control scan scope via a `--limit` flag
- **Domain boundary enforcement** — scanner stays within the target domain and does not follow external links
- **Request timeouts and error handling** — prevents hangs on unresponsive endpoints

---

## How It Works

Web Security Analyzer operates in three sequential phases:

```
Target URL
    │
    ▼
1. CRAWL
   └─ Fetches the target page, parses all anchor tags with BeautifulSoup,
      and enqueues every link that shares the same domain (netloc).
      Repeats iteratively until the crawl limit is reached or no new
      links are found. Each request uses a 5-second timeout.
    │
    ▼
2. ENDPOINT DISCOVERY
   └─ Maintains a deduplicated set of internal URLs discovered during
      crawling. These form the attack surface for the next phase.
    │
    ▼
3. PAYLOAD INJECTION & RESPONSE ANALYSIS
   └─ For each discovered URL, the scanner runs three checks in sequence:
      • XSS  — appends ?q=<script>alert('XSS')</script> and checks
               whether the raw payload is reflected in the response body.
      • SQLi — appends ?id=' OR 1=1 --  and scans the response for
               known database error strings (e.g. "SQL syntax", "mysql_fetch").
      • IDOR — inspects the URL structure for patterns like user_id=<int>
               combined with account-related path segments.
    │
    ▼
4. REPORTING
   └─ Aggregates all findings into a structured vulnerability list and
      renders a color-coded terminal dashboard showing vulnerability type,
      severity, affected URL, technical details, and remediation steps.
```

---

## Tech Stack

| Category | Technology |
|---|---|
| Language | Python 3 |
| HTTP Requests | `requests` |
| HTML Parsing | `beautifulsoup4` |
| Port/Service Scanning | `python-nmap` |
| Terminal Colors | `colorama` |
| CLI Argument Parsing | `argparse` (stdlib) |

---

## Installation

### Prerequisites

- Python 3.8 or higher
- `pip` package manager
- [Nmap](https://nmap.org/download.html) installed on the host system (required by `python-nmap`)

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/Web-Security-Analyzer.git
cd Web-Security-Analyzer

# 2. (Recommended) Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt
```

---

## Usage

```bash
python src/main.py -t <target-url> [-l <page-limit>]
```

### Arguments

| Flag | Long Flag | Required | Default | Description |
|---|---|---|---|---|
| `-t` | `--target` | Yes | — | Target URL to scan (e.g. `https://example.com`) |
| `-l` | `--limit` | No | `50` | Maximum number of pages to crawl |

### Examples

```bash
# Basic scan with default crawl limit (50 pages)
python src/main.py -t https://example.com

# Deep scan — crawl up to 200 pages
python src/main.py -t https://example.com -l 200

# Narrow scan — crawl only 10 pages (fast recon)
python src/main.py -t https://example.com -l 10
```

### Example Output

```
[*] Starting crawl on https://example.com (limit: 50)
[+] Crawled: https://example.com/
[+] Crawled: https://example.com/login
[+] Crawled: https://example.com/about
[+] Crawled: https://example.com/search
[+] Crawled: https://example.com/profile?user_id=123&account=view
[+] Crawled: https://example.com/comment
[*] Crawl complete. 6 pages discovered.

[*] Running vulnerability checks on 6 endpoints...

--- VULNERABILITY DASHBOARD (3 found) ---

1. SQL Injection (CRITICAL)
   URL: https://example.com/search?id=' OR 1=1 --
   Details: Possible SQL Injection detected - database error in response
   Remediation Steps: Use parameterized queries / prepared statements

2. Cross-Site Scripting - XSS (HIGH)
   URL: https://example.com/comment?q=<script>alert('XSS')</script>
   Details: Possible XSS detected - payload reflected in response
   Remediation Steps: Sanitize and escape all user-supplied input

3. Insecure Direct Object Reference - IDOR (MEDIUM)
   URL: https://example.com/profile?user_id=123&account=view
   Details: Possible IDOR detected - predictable object reference in URL
   Remediation Steps: Implement server-side authorization checks on all object access

[*] Scan complete.
```

> Output is color-coded in the terminal: CRITICAL findings in red, HIGH/MEDIUM in yellow, remediation steps in magenta, and crawl status in cyan.

---

## Use Cases

- **Security learning** — understand how XSS, SQLi, and IDOR are detected in practice by reading and extending the scanner logic
- **CTF and lab environments** — quickly enumerate and probe intentionally vulnerable applications (e.g., DVWA, WebGoat, HackTheBox)
- **Personal project auditing** — run a baseline scan against your own development or staging server before deployment
- **Pentesting automation scaffolding** — use as a starting framework to build a more comprehensive, custom scanner with additional payload lists and detection logic

---

## Project Structure

```
Web-Security-Analyzer/
├── src/
│   ├── main.py           # CLI entry point — argument parsing and scan orchestration
│   └── scanner.py        # Core WebScanner class — crawling and vulnerability checks
├── config/               # Reserved for future configuration files
├── docs/                 # Reserved for future documentation
├── testts/               # Reserved for future test suite
└── requirements.txt      # Python package dependencies
```

### Key Files

| File | Purpose |
|---|---|
| `src/main.py` | Parses CLI arguments, initializes the scanner, and drives the three-phase workflow (crawl → scan → report) |
| `src/scanner.py` | `WebScanner` class implementing domain crawling, XSS/SQLi/IDOR checks, and the results dashboard |
| `requirements.txt` | Pinned runtime dependencies |

---

## Supported Vulnerabilities

- **SQL Injection (SQLi)** — detects error-based injection via database error string leakage in HTTP responses
- **Cross-Site Scripting (XSS)** — detects reflected XSS by checking if an injected script tag is returned unescaped
- **Insecure Direct Object Reference (IDOR)** — flags URLs with predictable numeric object identifiers in account-related paths

---

## Security Capabilities

### Vulnerability Detection

| Vulnerability | Severity | Detection Method |
|---|---|---|
| SQL Injection (SQLi) | CRITICAL | Injects `' OR 1=1 --` into query parameters and checks the response for database error strings (`SQL syntax`, `mysql_fetch`) |
| Cross-Site Scripting (XSS) | HIGH | Injects `<script>alert('XSS')</script>` and checks whether the payload is reflected unescaped in the response body |
| Insecure Direct Object Reference (IDOR) | MEDIUM | Pattern-based analysis of URL structure for predictable object identifiers (e.g., `user_id=123`) |
| External Tool Findings | Varies | Integration hooks for ingesting results from Nmap and Nikto into the unified dashboard |

### Scanning Approach

- Uses a custom `User-Agent: Web-Security-Analyzer/1.0` header to identify itself during scans
- Enforces domain-scoped crawling — only follows links that share the same `netloc` as the target
- Applies a **5-second per-request timeout** to prevent hanging on slow or unresponsive endpoints
- Crawl scope is bounded by the `--limit` flag (default: **50 pages**, configurable to any integer)
- Each discovered endpoint is tested for all three vulnerability classes before moving to the next
- Collects all vulnerabilities into a structured list before rendering the final dashboard

---

## Limitations

- **Single-payload fuzzing** — XSS and SQLi checks each use one hardcoded payload. A WAF or context-aware encoding will bypass detection.
- **Error-based SQLi only** — blind, time-based, and out-of-band injection variants are not detected.
- **Pattern-based IDOR** — IDOR detection matches URL string patterns (`user_id=` + `account`) rather than testing actual access-control enforcement.
- **GET parameters only** — the scanner does not test POST bodies, JSON payloads, HTTP headers, or form fields.
- **No authentication support** — scans run as an unauthenticated session; endpoints behind login walls are not reachable.
- **No JavaScript rendering** — the crawler uses static HTML parsing; single-page applications (SPAs) that load content via JavaScript will have low link coverage.
- **External tool integration is a stub** — Nmap and Nikto result ingestion is scaffolded but not functionally implemented.
- **No rate limiting** — the scanner makes requests as fast as the network allows, which may trigger WAFs or rate-limit responses.
- **Domain-scoped only** — subdomains on a different `netloc` are not followed even if they belong to the same application.

---

## Future Improvements

- [ ] Expand XSS and SQLi checks with comprehensive payload wordlists
- [ ] Implement full IDOR detection beyond simple URL pattern matching
- [ ] Integrate live Nmap and Nikto result parsing
- [ ] Add support for authenticated scanning (cookie / token injection)
- [ ] Export reports to JSON, HTML, or PDF formats
- [ ] Introduce a configuration file (`config/`) for custom payloads and scan profiles
- [ ] Build out the test suite (`testts/`) with unit and integration tests
- [ ] Add rate-limiting / throttling to avoid triggering WAFs or rate limits
- [ ] Support scanning forms (POST-based injection testing)
- [ ] Add OWASP Top 10 coverage checklist

---

## License

This project is currently unlicensed. See [LICENSE](LICENSE) for details once added.

> For portfolio or educational use — contributions and feedback welcome.
