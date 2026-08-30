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


# R1 testing targets
#
# R1 Production gateway:
# 10.18.1.1
#
# R1 Administration gateway:
# 10.28.1.1
#
# R2:
# 10.13.13.2
#
# Site B Production gateway:
# 10.18.2.1
#
# Site B Administration gateway:
# 10.28.2.1

ping_tests = [
    {
        "destination": "10.18.1.1",
        "purpose": "Verify R1 Production VLAN gateway is reachable locally.",
    },
    {
        "destination": "10.28.1.1",
        "purpose": "Verify R1 Administration VLAN gateway is reachable locally.",
    },
    {
        "destination": "10.13.13.2",
        "purpose": "Verify the R1-R2 routed link.",
    },
    {
        "destination": "10.18.2.1",
        "purpose": "Verify R1 can reach the Site B Production gateway through the static route.",
    },
    {
        "destination": "10.28.2.1",
        "purpose": "Verify R1 can reach the Site B Administration gateway through the static route.",
    },
]


connection = None

try:
    connection = ConnectHandler(**r1)

    if r1["secret"]:
        connection.enable()

    print("=" * 60)
    print("R1 OPERATIONAL TESTING")
    print("Assignment 13 - Television Production Network")
    print("=" * 60)

    
    # Ping tests
    

    for test in ping_tests:

        destination = test["destination"]
        purpose = test["purpose"]

        print(f"\nTesting: {destination}")
        print(f"Purpose: {purpose}")
        print("-" * 60)

        output = connection.send_command(
            f"ping {destination}",
            expect_string=r"[#>]",
        )

        print(output)

    # --------------------------------------------------
    # Traceroute to R2
    # --------------------------------------------------

    print("\n\nTraceroute to R2")
    print("Purpose: Verify the path from R1 to the neighbouring router.")
    print("-" * 60)

    output = connection.send_command(
        "traceroute 10.13.13.2",
        expect_string=r"[#>]",
    )

    print(output)

    print("\n" + "=" * 60)
    print("R1 testing completed.")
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