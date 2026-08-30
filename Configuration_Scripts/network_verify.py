from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoTimeoutException,
    NetmikoAuthenticationException,
)


# NETWORK DEVICES
# Replace GNS3_VM_IP and TELNET ports with your actual values


devices = [
    {
        "name": "R1",
        "device_type": "cisco_ios_telnet",
        "host": "192.168.128.128",
        "username": "",
        "password": "",
        "secret": "",
        "port": 5000,
    },
    {
        "name": "R2",
        "device_type": "cisco_ios_telnet",
        "host": "192.168.128.128",
        "username": "",
        "password": "",
        "secret": "",
        "port": 5002,
    },
    {
        "name": "SW1",
        "device_type": "cisco_ios_telnet",
        "host": "192.168.128.128",
        "username": "",
        "password": "",
        "secret": "",
        "port": 5004,
    },
    {
        "name": "SW2",
        "device_type": "cisco_ios_telnet",
        "host": "192.168.128.128",
        "username": "",
        "password": "",
        "secret": "",
        "port": 5006,
    },
]



# NETWORK VERIFICATION COMMANDS


verification_commands = [
    [
        "R1",
        "show ip interface brief",
        "show ip route",
        "show running-config | section interface",
    ],

    [
        "R2",
        "show ip interface brief",
        "show ip route",
        "show running-config | section interface",
    ],

    [
        "SW1",
        "show vlan brief",
        "show interfaces trunk",
        "show interfaces status",
        "show mac address-table",
    ],

    [
        "SW2",
        "show vlan brief",
        "show interfaces trunk",
        "show interfaces status",
        "show mac address-table",
    ],
]



# RUN VERIFICATION


for device in devices:

    connection = None
    device_name = device["name"]

    connection_details = {
        key: value
        for key, value in device.items()
        if key != "name"
    }

    commands_for_device = []

    for command_group in verification_commands:
        if command_group[0] == device_name:
            commands_for_device = command_group[1:]
            break

    if not commands_for_device:
        print(f"\n{device_name}: No verification commands assigned.")
        continue

    try:

        print(f"\n{'=' * 60}")
        print(f"CONNECTING TO {device_name}")
        print(f"{'=' * 60}")

        connection = ConnectHandler(**connection_details)

        if connection_details["secret"]:
            connection.enable()

        for command in commands_for_device:

            print(f"\n--- {device_name}: {command} ---")

            output = connection.send_command(
                command,
                read_timeout=30
            )

            print(output)

    except NetmikoTimeoutException:

        print(
            f"{device_name}: Connection timed out. "
            "Check GNS3 VM IP, TELNET port and device state."
        )

    except NetmikoAuthenticationException:

        print(
            f"{device_name}: Authentication failed. "
            "Check username/password/enable password."
        )

    except Exception as error:

        print(f"{device_name}: Unexpected error: {error}")

    finally:

        if connection is not None:
            connection.disconnect()


print("\nNetwork verification completed.")