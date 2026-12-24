# Local Loopback Demo Evidence

The attached text and JSON record a local demonstration that started three temporary services bound only to `127.0.0.1`, collected their banners/HTTP headers, and shut them down. It uses Python's standard library. It is not output from Nmap, Nikto, ZAP, Nessus, GVM, or Nuclei, and it does not replace the scanner evidence required by the assignment. No external or third-party host was contacted.

Files:
- `actual_loopback_output.txt` — captured console output.
- `actual_loopback_result.json` — structured results and selected ephemeral ports.
- `..\\..\\Task_04_Host_and_Port_Discovery_with_Nmap\\Source_Code\\localhost_lab_demo.py` — source for the local demonstration.
