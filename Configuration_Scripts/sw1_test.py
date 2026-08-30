from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoTimeoutException,
    NetmikoAuthenticationException,
)

# SW1 connection information
sw1 = {
    "device_type": "cisco_ios_telnet",
    "host": "192.168.128.128",
    "username": "",
    "password": "",
    "secret": "",
    "port": 5004,
}


# Operational tests for SW1
#
# These tests verify that:
# 1. VLANs are active.
# 2. Access ports are operational.
# 3. The trunk is operational.
# 4. MAC addresses are being learned.

test_commands = [
    "show vlan brief",
    "show interfaces status",
    "show interfaces trunk",
    "show mac address-table",
]


connection = None

try:
    connection = ConnectHandler(**sw1)

    if sw1["secret"]:
        connection.enable()

    print("=" * 60)
    print("SW1 OPERATIONAL TESTING")
    print("Assignment 13 - Television Production Network")
    print("=" * 60)

    for command in test_commands:

        print(f"\n\nTEST: {command}")
        print("-" * 60)

        output = connection.send_command(command)
        print(output)

    print("\n" + "=" * 60)
    print("SW1 testing completed.")
    print("=" * 60)


except NetmikoTimeoutException:
    print(
        "Connection timed out. Check the GNS3 VM/server IP, "
        "TELNET port, and SW1 status."
    )


except NetmikoAuthenticationException:
    print(
        "Authentication failed. Check the username, "
        "password, and enable password."
    )


except Exception as error:
    print(f"Unexpected error: {error}")


finally:
    if connection is not None:
        connection.disconnect()