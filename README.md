## Raspberry Pi Security Monitor

A personal cybersecurity home lab project using Raspberry Pi,
Linux and Python.

### Background

While reviewing SSH authentication logs on my Raspberry Pi,
I noticed several failed login attempts likely caused by my own
incorrect passwords and usernames.

it intrigued me about how to distinguish normal user
mistakes from potentially suspicious login activity.

### Current Features

- Analyse SSH authentication logs
- Count successful and failed password attempts
- Extract source IP addresses
- Track failed login attempts per IP address

### Technologies

- Raspberry Pi
- Linux (Debian)
- Python 3
- SSH
- journalctl

### Usage

```bash
python3 ssh_monitor.py
```

### Sample Output

```text
Total failed login attempts: 6
Total successful login attempts: 2
{'192.0.2.25': 5, '192.0.2.30': 1}
```

Real authentication logs are excluded from this repository.
