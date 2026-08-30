from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoTimeoutException,
    NetmikoAuthenticationException,
)

# SW2 connection information
sw2 = {
    "device_type": "cisco_ios_telnet",
    "host": "192.168.128.128",
    "username": "",
    "password": "",
    "secret": "",
    "port": 5006,
}


# Operational tests for SW2

test_commands = [
    "show vlan brief",
    "show interfaces status",
    "show interfaces trunk",
    "show mac address-table",
]


connection = None

try:
    connection = ConnectHandler(**sw2)

    if sw2["secret"]:
        connection.enable()

    print("=" * 60)
    print("SW2 OPERATIONAL TESTING")
    print("Assignment 13 - Television Production Network")
    print("=" * 60)

    for command in test_commands:

        print(f"\n\nTEST: {command}")
        print("-" * 60)

        output = connection.send_command(command)
        print(output)

    print("\n" + "=" * 60)
    print("SW2 testing completed.")
    print("=" * 60)


except NetmikoTimeoutException:
    print(
        "Connection timed out. Check the GNS3 VM/server IP, "
        "TELNET port, and SW2 status."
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