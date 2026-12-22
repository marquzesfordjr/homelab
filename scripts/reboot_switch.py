#!/usr/bin/env python3
"""Save the config and reboot a TP-Link JetStream switch (password auth only)."""
import os
import sys
import time

from netmiko import ConnectHandler

host, user = sys.argv[1], sys.argv[2]

conn = ConnectHandler(
    device_type="tplink_jetstream_ssh",
    host=host,
    username=user,
    password=os.environ["SWITCH_PASSWORD"],
    use_keys=False,
    allow_agent=False,
)

conn.send_command_timing("copy running-config startup-config")
time.sleep(5)

out = conn.send_command_timing("reboot")
if "y/n" in out.lower() or "continue" in out.lower():
    conn.send_command_timing("y")

print(f"{host}: reboot sent")
