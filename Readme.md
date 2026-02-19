# Automated Subdomain Enumeration Tool

A powerful Python script that discovers subdomains of a target domain using Certificate Transparency logs from crt.sh. The tool checks subdomain availability, resolves IP addresses, and presents results in a clean, tabular format.

## Features

- **Certificate Transparency Scraping**: Extracts subdomains from crt.sh database
- **Live Subdomain Detection**: Tests if subdomains are accessible via HTTP
- **IP Address Resolution**: Resolves live subdomains to their IP addresses
- **Clean Tabular Output**: Uses tabulate library for professional formatting
- **Duplicate Filtering**: Automatically removes duplicate subdomains
- **Error Handling**: Robust error handling for network issues

## Requirements

- Python 3.6+
- Required Python packages:
  - `requests` - For HTTP requests and connectivity checks
  - `beautifulsoup4` - For HTML parsing and data extraction
  - `tabulate` - For formatted table output

## Installation

1. **Clone or download the script** to your local machine

2. **Install required dependencies**:
   ```bash
   pip install requests beautifulsoup4 tabulate
   ```

   Or if using a specific Python version:
   ```bash
   python3.12 -m pip install requests beautifulsoup4 tabulate
   ```

## Usage

### Basic Usage

```bash
python main.py
```

The script will prompt you to enter a target domain.

### Example Session

```
Enter the target domain (example.com): google.com

[+] Fetching subdomains from crt.sh...

[+] Found 45 possible subdomains.

+--------------------------------+-----------------+---------+
| Subdomain                      | IP Address      | Status  |
+================================+=================+=========+
| accounts.google.com            | 142.250.190.77  | ✔ LIVE  |
+--------------------------------+-----------------+---------+
| admin.google.com               | 142.250.190.78  | ✔ LIVE  |
+--------------------------------+-----------------+---------+
| api.google.com                 | 142.250.190.79  | ✔ LIVE  |
+--------------------------------+-----------------+---------+
| test-subdomain.google.com      | N/A             | ✘ DEAD  |
+--------------------------------+-----------------+---------+
```

## How It Works

### 1. Subdomain Discovery
- Queries crt.sh (Certificate Transparency database)
- Parses HTML response to extract subdomain names
- Filters and deduplicates results
- Uses User-Agent header to avoid blocking

### 2. Live Status Check
- Sends HTTP GET request to each subdomain
- Considers subdomain "live" if it returns HTTP 200
- Uses 5-second timeout to avoid hanging
- Gracefully handles connection errors

### 3. IP Resolution
- Uses Python's socket library to resolve DNS
- Only resolves IP for live subdomains
- Shows "N/A" for dead or unresolvable subdomains

## Output Explanation

### Status Indicators
- **✔ LIVE**: Subdomain responds to HTTP requests (status code 200)
- **✘ DEAD**: Subdomain doesn't respond or returns error
- **N/A**: IP address could not be resolved (for dead subdomains)

### Table Columns
- **Subdomain**: The discovered subdomain name
- **IP Address**: Resolved IPv4 address (N/A if not resolvable)
- **Status**: Live/dead status with visual indicators

### Progress Messages
- `[+] Fetching subdomains from crt.sh...`: Starting the discovery process
- `[+] Found X possible subdomains.`: Number of unique subdomains discovered
- `[-] Failed to connect to crt.sh`: Network error during discovery
- `[-] No subdomains found.`: No results returned from crt.sh

## Sample Output

```
Enter the target domain (example.com): example.com

[+] Fetching subdomains from crt.sh...

[+] Found 12 possible subdomains.

+----------------------+-----------------+---------+
| Subdomain            | IP Address      | Status  |
+======================+=================+=========+
| www.example.com      | 93.184.216.34   | ✔ LIVE  |
+----------------------+-----------------+---------+
| mail.example.com     | 93.184.216.35   | ✔ LIVE  |
+----------------------+-----------------+---------+
| api.example.com      | N/A             | ✘ DEAD  |
+----------------------+-----------------+---------+
| test.example.com     | N/A             | ✘ DEAD  |
+----------------------+-----------------+---------+
| dev.example.com      | 93.184.216.36   | ✔ LIVE  |
+----------------------+-----------------+---------+
```

## Data Sources

### Certificate Transparency (crt.sh)
- Public database of SSL/TLS certificates
- Required by CA/Browser Forum standards
- Contains historical certificate data
- Excellent source for subdomain discovery

### Why crt.sh?
- **Comprehensive**: Contains certificates from all major CAs
- **Free**: No API keys or costs required
- **Historical**: Includes expired certificates
- **Legal**: Public certificate transparency data

## Limitations

- **HTTP Only**: Only checks HTTP (port 80) availability
- **Rate Limiting**: crt.sh may rate limit requests
- **Certificate Dependent**: Only finds subdomains with SSL certificates
- **No Wildcard Detection**: May miss dynamic subdomains
- **Basic Liveness Check**: Simple HTTP 200 check only

## Ethical Usage

- Only enumerate subdomains for domains you own or have permission to test
- Respect robots.txt and terms of service
- Use for legitimate security research and testing
- Avoid using for malicious reconnaissance
- Consider the legal implications in your jurisdiction

## Troubleshooting

### Common Issues

**ModuleNotFoundError**: Install required packages
```bash
pip install requests beautifulsoup4 tabulate
```

**Failed to connect to crt.sh**: Check internet connection and try again

**No subdomains found**: Domain may not have certificates or be very new

**All subdomains show as DEAD**: Target may be blocking requests or have strict firewall rules

**Script hangs**: Some subdomains may have slow responses; the script has 5-second timeouts

### Network Issues
- Ensure stable internet connection
- Some corporate networks block crt.sh
- Try using a VPN if blocked
- Check firewall settings

### Performance Tips
- Large domains may return many results
- The script processes subdomains sequentially
- Live checks may take time for large result sets
- Consider filtering results if too many subdomains

## Advanced Usage

### Integration with Other Tools
The tabular output can be piped to other tools:
```bash
python main.py | grep "✔ LIVE" | cut -d'|' -f2 | tr -d ' ' > live_subdomains.txt
```

### Customizing the Script
- Modify timeout values in the code
- Add HTTPS checks alongside HTTP
- Implement concurrent checking with threading
- Add additional data sources beyond crt.sh

## Real-World Applications

### Bug Bounty Hunting
- Discover forgotten subdomains that may be vulnerable
- Find development/staging environments
- Identify potential attack surfaces

### Penetration Testing
- Map complete attack surface
- Find misconfigured subdomains
- Discover internal systems exposed externally

### Security Research
- Monitor subdomain changes over time
- Track certificate issuance patterns
- Research domain infrastructure

## Contributing

Feel free to enhance the tool by:
- Adding more data sources (VirusTotal, Shodan, etc.)
- Implementing concurrent scanning
- Adding HTTPS/SSL verification
- Creating output formats (JSON, CSV)
- Adding subdomain takeover checks
