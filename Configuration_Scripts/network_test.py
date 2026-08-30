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
]


# NETWORK TESTS


testing_commands = [

    [
        "R1",

        # R1 -> R2 link
        "ping 10.13.13.2",

        # Production A -> Production B network
        "ping 10.18.2.254",

        # Administration A -> Administration B network
        "ping 10.28.2.254",

      # Local inter-VLAN test (source from Production to Admin)
"ping 10.28.1.1 source 10.18.1.1",

        # Trace path toward Production B
        "traceroute 10.18.2.254",
    ],

    [
        "R2",

        # R2 -> R1 link
        "ping 10.13.13.1",

        # Production B -> Production A network
        "ping 10.18.1.254",

        # Administration B -> Administration A network
        "ping 10.28.1.254",

       # Local inter-VLAN test (source from Admin to Production)
       "ping 10.18.2.1 source 10.28.2.1",

        # Trace path toward Production A
        "traceroute 10.18.1.254",
    ],
]


# RUN NETWORK TESTS

for device in devices:

    connection = None
    device_name = device["name"]

    connection_details = {
        key: value
        for key, value in device.items()
        if key != "name"
    }

    commands_for_device = []

    for command_group in testing_commands:

        if command_group[0] == device_name:
            commands_for_device = command_group[1:]
            break

    if not commands_for_device:

        print(
            f"\n{device_name}: "
            "No network tests have been assigned."
        )

        continue

    try:

        print(f"\n{'=' * 60}")
        print(f"CONNECTING TO {device_name}")
        print(f"{'=' * 60}")

        connection = ConnectHandler(**connection_details)

        if connection_details["secret"]:
            connection.enable()

        for command in commands_for_device:

            print(
                f"\n--- {device_name}: "
                f"Testing {command} ---"
            )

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

        print(
            f"{device_name}: Unexpected error: {error}"
        )

    finally:

        if connection is not None:
            connection.disconnect()


print("\nNetwork testing completed.")
