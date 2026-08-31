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


 


commands = [

    # Hostname
    "hostname SW2",


    # Production VLAN
    
    "vlan 18",
    "name Production",

    
    # Administration VLAN
    
    "vlan 28",
    "name Administration",

    
    # Production access port
    
    "interface GigabitEthernet0/2",
    "switchport mode access",
    "switchport access vlan 18",
    "no shutdown",

    
    # Administration access port

    "interface GigabitEthernet0/3",
    "switchport mode access",
    "switchport access vlan 28",
    "no shutdown",

    
    # Trunk to R2
    
    "interface GigabitEthernet0/1",
    "switchport trunk encapsulation dot1q",
    "switchport mode trunk",
    "switchport trunk allowed vlan 18,28",
    "no shutdown",
]


connection = None

try:
    connection = ConnectHandler(**sw2)

    try:
        connection.enable()
    except Exception:
        pass

    output = connection.send_config_set(commands)
    print(output)

    connection.save_config()

    print("\nSwitch configuration completed successfully.")

except NetmikoTimeoutException:
    print(
        "Connection timed out. Check the GNS3 VM IP address, "
        "TELNET console port, GNS3 VM, and switch state."
    )

except NetmikoAuthenticationException:
    print(
        "Authentication failed. Check the username, password, "
        "and enable password."
    )

except Exception as error:
    print(f"Unexpected error: {error}")

finally:
    if connection is not None:
        connection.disconnect()
