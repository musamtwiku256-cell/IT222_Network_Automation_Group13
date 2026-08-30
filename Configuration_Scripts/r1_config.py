from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoTimeoutException,
    NetmikoAuthenticationException,
)

# R1 connection information
# Replace the GNS3 VM/server IP and TELNET port
# with the actual values from your GNS3 project.

r1 = {
    "device_type": "cisco_ios_telnet",
    "host": "192.168.128.128",
    "username": "",
    "password": "",
    "secret": "",
    "port": 5000,
}


commands = [

    # Hostname
    "hostname R1",

    # Connection to SW1
    # Physical interface is used as
    # the parent interface for
    # router-on-a-stick.
    
    "interface GigabitEthernet0/0",
    "no ip address",
    "no shutdown",

    
    # Production VLAN 18

    "interface GigabitEthernet0/0.18",
    "encapsulation dot1Q 18",
    "ip address 10.18.1.1 255.255.255.0",

    
    # Administration VLAN 28

    "interface GigabitEthernet0/0.28",
    "encapsulation dot1Q 28",
    "ip address 10.28.1.1 255.255.255.0",

    
    # R1-R2 routed link
    
    "interface GigabitEthernet0/1",
    "ip address 10.13.13.1 255.255.255.252",
    "no shutdown",

    
    # Static routes to Site B
    
    "ip route 10.18.2.0 255.255.255.0 10.13.13.2",
    "ip route 10.28.2.0 255.255.255.0 10.13.13.2",
]


connection = None

try:
    # Connect to R1 through GNS3 TELNET.
    connection = ConnectHandler(**r1)

    # Enter privileged EXEC mode if required.
    if r1["secret"]:
        connection.enable()

    # Send the configuration commands.
    output = connection.send_config_set(commands)

    print(output)

    # Save configuration.
    connection.save_config()

    print("\nR1 configuration completed successfully.")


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