from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoTimeoutException,
    NetmikoAuthenticationException,
)

# R1 connection information
r1 = {
    "device_type": "cisco_ios_telnet",
    "host": "192.168.128.128",
    "username": "",
    "password": "",
    "secret": "",
    "port": 5000,
}

# Verification commands 
verification_commands = [
    # Check physical interface status and IP addresses
    "show ip interface brief",

    # Check router routing table
    "show ip route",

    # Check detailed configuration of the
    # router-to-switch interface
    "show running-config interface GigabitEthernet0/0",

    # Check Production subinterface
    "show running-config interface GigabitEthernet0/0.18",

    # Check Administration subinterface
    "show running-config interface GigabitEthernet0/0.28",

    # Check R1-R2 routed interface
    "show running-config interface GigabitEthernet0/1",
]


connection = None

try:
    connection = ConnectHandler(**r1)

    if r1["secret"]:
        connection.enable()

    print("=" * 60)
    print("R1 VERIFICATION")
    print("Assignment 13 - Television Production Network")
    print("=" * 60)

    for command in verification_commands:
        print(f"\n\n>>> {command}")
        print("-" * 60)

        output = connection.send_command(command)
        print(output)

    print("\n" + "=" * 60)
    print("R1 verification completed.")
    print("=" * 60)


except NetmikoTimeoutException:
    print(
        "Connection timed out. Check the GNS3 VM/server IP, "
        "TELNET port, and R1 status."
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