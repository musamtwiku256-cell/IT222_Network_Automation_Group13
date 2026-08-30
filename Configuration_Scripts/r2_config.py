from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoTimeoutException,
    NetmikoAuthenticationException,
)

# R2 connection information
r2 = {
    "device_type": "cisco_ios_telnet",
    "host": "192.168.128.128",
    "username": "",
    "password": "",
    "secret": "",
    "port": 5002,
}

commands = [

    # Hostname
    "hostname R2",

    # Connection to SW2
    # Parent interface for
    # router-on-a-stick
    "interface GigabitEthernet0/0",
    "no ip address",
    "no shutdown",

    # Production VLAN 18
    "interface GigabitEthernet0/0.18",
    "encapsulation dot1Q 18",
    "ip address 10.18.2.1 255.255.255.0",

    # Administration VLAN 28
    "interface GigabitEthernet0/0.28",
    "encapsulation dot1Q 28",
    "ip address 10.28.2.1 255.255.255.0",

    # R1-R2 routed link
    "interface GigabitEthernet0/1",
    "ip address 10.13.13.2 255.255.255.252",
    "no shutdown",

    # Static routes to Site A
    "ip route 10.18.1.0 255.255.255.0 10.13.13.1",
    "ip route 10.28.1.0 255.255.255.0 10.13.13.1",
]


connection = None

try:
    # Connect to R2 through GNS3 TELNET.
    connection = ConnectHandler(**r2)

    if r2["secret"]:
        connection.enable()

    # Send configuration.
    output = connection.send_config_set(commands)

    print(output)

    # Save configuration.
    connection.save_config()

    print("\nR2 configuration completed successfully.")


except NetmikoTimeoutException:
    print(
        "Connection timed out. Check the GNS3 VM/server IP, "
        "TELNET port, and R2 status."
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