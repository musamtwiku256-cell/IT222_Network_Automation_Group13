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


# R2 operational tests

ping_tests = [
    {
        "destination": "10.18.2.1",
        "purpose": "Verify R2 Production VLAN gateway is reachable.",
    },
    {
        "destination": "10.28.2.1",
        "purpose": "Verify R2 Administration VLAN gateway is reachable.",
    },
    {
        "destination": "10.13.13.1",
        "purpose": "Verify the R1-R2 routed link.",
    },
    {
        "destination": "10.18.1.1",
        "purpose": "Verify R2 can reach the Site A Production gateway through the static route.",
    },
    {
        "destination": "10.28.1.1",
        "purpose": "Verify R2 can reach the Site A Administration gateway through the static route.",
    },
]


connection = None

try:
    connection = ConnectHandler(**r2)

    if r2["secret"]:
        connection.enable()

    print("=" * 60)
    print("R2 OPERATIONAL TESTING")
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

    # -----------------------------
    # Traceroute to R1
    # -----------------------------

    print("\n\nTraceroute to R1")
    print("Purpose: Verify the path from R2 to the neighbouring router.")
    print("-" * 60)

    output = connection.send_command(
        "traceroute 10.13.13.1",
        expect_string=r"[#>]",
    )

    print(output)

    print("\n" + "=" * 60)
    print("R2 testing completed.")
    print("=" * 60)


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