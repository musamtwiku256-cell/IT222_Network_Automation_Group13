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


verification_commands = [

    # VLAN verification
    "show vlan brief",

    # Interface status
    "show interfaces status",

    # Trunk verification
    "show interfaces trunk",

    # MAC address learning
    "show mac address-table",

    # Verify the trunk interface configuration
    "show running-config interface GigabitEthernet0/1",

    # Verify Production access port
    "show running-config interface GigabitEthernet0/2",

    # Verify Administration access port
    "show running-config interface GigabitEthernet0/3",
]


connection = None

try:
    connection = ConnectHandler(**sw1)

    try:
        connection.enable()
    except Exception:
        pass

    print("=" * 60)
    print("SW1 VERIFICATION")
    print("Assignment 13 - Television Production Network")
    print("=" * 60)

    for command in verification_commands:

        print(f"\n\n>>> {command}")
        print("-" * 60)

        output = connection.send_command(command)
        print(output)

    print("\n" + "=" * 60)
    print("SW1 verification completed.")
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