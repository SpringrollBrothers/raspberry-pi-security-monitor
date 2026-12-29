## SSH Authentication Log Analyzer

A small Python script that reads a sample SSH log, counts failed and successful password attempts, and groups failures by source IP address.

### Why I built it

While reviewing SSH logs on my Raspberry Pi 5 with `journalctl`, I noticed failed logins that I may have caused by mistyping my username or password. That made me wonder how to tell an ordinary mistake from activity worth investigating.

### Run the example

From the repository root, run the script with Python 3. It uses only the standard library.

```bash
python3 ssh_monitor.py
```

The script reads [sample_auth.log](./sample_auth.log) once and exits. It uses synthetic data. Real authentication logs are excluded from the repository.

### Sample output

```text
Total failed login attempts: 6
Total successful login attempts: 2
{'192.0.2.25': 5, '192.0.2.30': 1}
```

### What I would investigate

In the sample log, five of the six failures came from `192.0.2.25` within 40 seconds. They involved two usernames, `admin` and `root`. Both successful logins came from other addresses.

I would check whether the source was a known device and whether the attempts matched expected activity. The count alone cannot establish intent.

### Scope and limitations

- The script counts `Failed password` and `Accepted password` entries. It does not count public key logins.
- It expects the sample log format, including an address after `from` on each failed attempt.
- I identified the time span and usernames by reading the sample. The script does not calculate time windows, monitor live events or generate alerts.
