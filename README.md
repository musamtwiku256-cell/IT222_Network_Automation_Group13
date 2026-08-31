# IT 222 Network Automation Assignment -- Group 13

## Television Production Network

Course:Data Communication and Advanced Networking
Course Code: IT 222
Assignment: 13
Scenario: Television Production Network
Group: 13

### Group Members

 | No. | Name                        | Registration Number |
|:---:|:---------------------------|:-------------------:|
| 1   | MUSA DAUDI MTWIKU           | 2024/1313           |
| 2   | JUSTIN YOHANA MGONJA        | 2024/0429           |
| 3   | ALPHONCE AGUSTINO ALPHONCE  | 2024/0728           |
| 4   | NEHEMIA LUITIKO GWAPONILE   | 2024/0963           |



## 1. Project Overview

This project implements a **Television Production Network** connecting
two production locations.

The network separates **Production** and **Administration** systems
using VLANs, provides inter-VLAN routing through router-on-a-stick,
connects the two sites using a routed point-to-point link, and uses
static routing to provide communication between the sites.

The configuration, verification, and testing activities are automated
using **Python and Netmiko** in a **GNS3** environment.

The project follows the required workflow:

``` text
Scenario Requirements
        ↓
GNS3 Topology
        ↓
Python / Netmiko Configuration
        ↓
Device Verification
        ↓
Device Testing
        ↓
Integrated Network Verification
        ↓
End-to-End Network Testing
        ↓
Documentation
```



## 2. Network Objectives

The implementation is designed to:

1.  Separate Production and Administration systems.
2.  Create and use VLAN 18 for Production.
3.  Create and use VLAN 28 for Administration.
4.  Assign end devices to the correct VLANs.
5.  Configure 802.1Q trunks between routers and switches.
6.  Provide router-on-a-stick inter-VLAN routing.
7.  Connect Site A and Site B using the R1--R2 routed link.
8.  Configure static routes between the two locations.
9.  Automate Cisco device configuration using Python and Netmiko.
10. Verify the configuration using Python scripts.
11. Test network connectivity and operational behaviour.
12. Demonstrate end-to-end communication required by the television
    production scenario.



## 3. Network Topology

The implemented logical architecture is:

``` text
                    SITE A
        Production PC       Administration PC
              |                     |
              +--------- SW1 -------+
                         |
                    802.1Q Trunk
                         |
                         R1
                    Gi0/0  |  Gi0/1
                           |
                    10.13.13.0/30
                           |
                    Gi0/1  |  Gi0/0
                         R2
                         |
                    802.1Q Trunk
                         |
                        SW2
              +----------+----------+
              |                     |
        Production PC       Administration PC
                    SITE B
```

### Main Devices

-   **R1** -- Router for Site A
-   **R2** -- Router for Site B
-   **SW1** -- Switch for Site A
-   **SW2** -- Switch for Site B
-   **PC-PROD-A** -- Production host at Site A
-   **PC-ADMIN-A** -- Administration host at Site A
-   **PC-PROD-B** -- Production host at Site B
-   **PC-ADMIN-B** -- Administration host at Site B


## 4. VLAN and IP Addressing Plan

### VLANs

    VLAN ID Name             Purpose
  --------- ---------------- ------------------------
         18 Production       Production systems
         28 Administration   Administration systems

### Site A

  Network          Purpose          Gateway
  ---------------- ---------------- -------------
  `10.18.1.0/24`   Production       `10.18.1.1`
  `10.28.1.0/24`   Administration   `10.28.1.1`

R1 subinterfaces:

  Interface      VLAN IP Address
  ------------ ------ ----------------
  `Gi0/0.18`       18 `10.18.1.1/24`
  `Gi0/0.28`       28 `10.28.1.1/24`

### Site B

  Network          Purpose          Gateway
  ---------------- ---------------- -------------
  `10.18.2.0/24`   Production       `10.18.2.1`
  `10.28.2.0/24`   Administration   `10.28.2.1`

R2 subinterfaces:

  Interface      VLAN IP Address
  ------------ ------ ----------------
  `Gi0/0.18`       18 `10.18.2.1/24`
  `Gi0/0.28`       28 `10.28.2.1/24`

### R1--R2 Routed Link

  Device   Interface   IP Address
  -------- ----------- -----------------
  R1       `Gi0/1`     `10.13.13.1/30`
  R2       `Gi0/1`     `10.13.13.2/30`

**Routing method:** Static routing.


## 5. End-Device Addressing

To make the PCs easy to identify, the host address `.254` is used
consistently.

  ------------------------------------------------------------------------------
  Device         Role              IP Address      Mask           Default
                                                                  Gateway
  -------------- ----------------- --------------- -------------- --------------
  PC-PROD-A      Production, Site  `10.18.1.254`   `/24`          `10.18.1.1`
                 A                                                

  PC-ADMIN-A     Administration,   `10.28.1.254`   `/24`          `10.28.1.1`
                 Site A                                           

  PC-PROD-B      Production, Site  `10.18.2.254`   `/24`          `10.18.2.1`
                 B                                                

  PC-ADMIN-B     Administration,   `10.28.2.254`   `/24`          `10.28.2.1`
                 Site B                                           
  ------------------------------------------------------------------------------

### VPCS configuration example

VPCS does **not** use the Cisco `enable` command.

For example:

``` text
PC-PROD-A> ip 10.18.1.254/24 10.18.1.1
PC-PROD-A> show ip
PC-PROD-A> ping 10.18.1.1
```

The same approach is used for the other PCs with their respective
addresses above.



## 6. Switching Design

Both switches implement VLAN separation.

### VLAN 18 -- Production

Production end-device ports are configured as access ports in VLAN 18:

``` text
switchport mode access
switchport access vlan 18
```

### VLAN 28 -- Administration

Administration end-device ports are configured as access ports in VLAN
28:

``` text
switchport mode access
switchport access vlan 28
```

### Router-to-Switch Trunk

The router-facing switch port is configured as an 802.1Q trunk so that
VLAN 18 and VLAN 28 can reach the router.

This supports router-on-a-stick routing.

The exact physical access-port assignments must match the GNS3 topology
used by the group.


## 7. Routing Design

The network uses **static routing**.

R1 and R2 are directly connected through:

``` text
10.13.13.0/30
```

R1 uses R2 (`10.13.13.2`) as the next hop for Site B networks.

R2 uses R1 (`10.13.13.1`) as the next hop for Site A networks.

The required remote networks are:

``` text
Site A Production       10.18.1.0/24
Site A Administration   10.28.1.0/24

Site B Production       10.18.2.0/24
Site B Administration   10.28.2.0/24
```

Verification is performed with:

``` text
show ip route
show ip interface brief
```



## 8. Python and Netmiko Automation

Python scripts use **Netmiko** to connect to Cisco IOS devices through
the GNS3 TELNET console.

The scripts automate three main activities:

### Configuration

``` text
r1_config.py
r2_config.py
sw1_config.py
sw2_config.py
```

These configure interfaces, IP addressing, VLANs, trunks, router
subinterfaces, and routing requirements.

### Verification

``` text
r1_verify.py
r2_verify.py
sw1_verify.py
sw2_verify.py
network_verify.py
```

Typical verification commands include:

``` text
show ip interface brief
show ip route
show vlan brief
show interfaces trunk
show interfaces status
show mac address-table
```

### Testing

``` text
r1_test.py
r2_test.py
sw1_test.py
sw2_test.py
network_test.py
```

Testing focuses on connectivity and the operational requirements of the
scenario.

## 8.1 Scenario Requirements Analysis
| Requirement | Configuration | Verification | Test |
| :--- | :--- | :--- | :--- |
| **Separate Production and Administration traffic** | Create VLAN 18 (Production) and VLAN 28 (Administration). Assign Gi0/2 to VLAN 18 and Gi0/3 to VLAN 28 on SW1 and SW2. | `show vlan brief` confirms VLANs exist and ports are assigned. `show interfaces status` confirms ports are up. | R1 and R2 ping their Production (`10.18.1.1`, `10.18.2.1`) and Administration (`10.28.1.1`, `10.28.2.1`) gateways. |
| **Carry VLANs to the router** | Configure 802.1Q trunks on SW1/SW2 Gi0/1. Allow VLAN 18 and 28. | `show interfaces trunk` confirms Gi0/1 is trunking and VLANs 18,28 are allowed. | Traffic reaches router subinterfaces (validated by local gateway pings). |
| **Router-on-a-stick inter-VLAN routing** | R1: subinterfaces `.18` (10.18.1.1/24) and `.28` (10.28.1.1/24) with dot1Q encapsulation. R2: `.18` (10.18.2.1/24) and `.28` (10.28.2.1/24). | `show ip interface brief` shows subinterfaces up/up. `show run` confirms encapsulation. | Extended pings: R1 `ping 10.28.1.1 source 10.18.1.1`. R2 `ping 10.18.2.1 source 10.28.2.1`. |
| **Connect Site A and Site B** | Configure R1 Gi0/1 (10.13.13.1/30) and R2 Gi0/1 (10.13.13.2/30). No shutdown. | `show ip interface brief` shows Gi0/1 up/up on both routers. | R1 pings `10.13.13.2`. R2 pings `10.13.13.1`. |
| **Inter-site end-to-end communication** | Static routes: R1 to `10.18.2.0/24` & `10.28.2.0/24` via `10.13.13.2`. R2 to `10.18.1.0/24` & `10.28.1.0/24` via `10.13.13.1`. | `show ip route` shows remote routes with correct next-hop. | R1 pings `10.18.2.254` (Prod B) and `10.28.2.254` (Admin B). R2 pings `10.18.1.254` (Prod A) and `10.28.1.254` (Admin A). |
| **Automate with Python and Netmiko** | Implement configuration, verification, and testing using Python scripts with Netmiko. | `network_verify.py` executes `show` commands across all devices automatically. | `network_test.py` executes all end-to-end tests and outputs results to console. |

## 9. Integrated Network Verification

`network_verify.py` verifies the complete network rather than checking
only one device.

It should provide evidence that:

-   VLAN 18 exists and is used for Production.
-   VLAN 28 exists and is used for Administration.
-   Switch access ports are correctly assigned.
-   Router-to-switch trunks are operational.
-   R1 and R2 interfaces have the correct addresses.
-   Router subinterfaces are operational.
-   The R1--R2 routed link is operational.
-   Static routes to remote networks are present.

The purpose of verification is to confirm that the intended
configuration actually exists on the devices.



## 10. Integrated Network Testing

`network_test.py` performs network-level connectivity tests.

### Test 1 -- R1 to R2

``` text
R1 → 10.13.13.2
```

Expected result:

``` text
Success rate = 100%
```

### Test 2 -- R2 to R1

``` text
R2 → 10.13.13.1
```

Expected result:

``` text
Success rate = 100%
```

### Test 3 -- Site A to Site B Production

``` text
PC-PROD-A  →  PC-PROD-B
10.18.1.254 → 10.18.2.254
```

Expected result: Successful communication.

### Test 4 -- Site A to Site B Administration

``` text
PC-ADMIN-A → PC-ADMIN-B
10.28.1.254 → 10.28.2.254
```

Expected result: Successful communication.

### Test 5 -- Local Gateway Tests

Each PC should first successfully ping its own default gateway.

Examples:

``` text
PC-PROD-A   → 10.18.1.1
PC-ADMIN-A  → 10.28.1.1
PC-PROD-B   → 10.18.2.1
PC-ADMIN-B  → 10.28.2.1
```

This helps isolate local VLAN/access-port problems before performing
end-to-end tests.



## 11. Important Testing Principle

Testing is performed in stages.

``` text
PC → Local Gateway
        ↓
Router → Router
        ↓
Router → Remote Gateway
        ↓
PC → Remote PC
```

If a local gateway test fails, troubleshoot the local PC, access port,
VLAN, trunk, or router subinterface before troubleshooting static
routes.

If the R1--R2 test succeeds but remote PCs cannot be reached, check:

-   Static routes
-   Remote router subinterfaces
-   Switch VLAN assignment
-   Switch trunk
-   PC IP address
-   PC default gateway
-   Physical/GNS3 links



## 12. Traceroute Note

The main connectivity tests use `ping`.

Traceroute is not required to prove basic reachability. In some
GNS3/Netmiko sessions, prompt detection can cause an error after a
traceroute command even when the network itself is working.

Therefore, `ping` is the primary operational connectivity test for this
project.



## 13. How to Run the Project

### Step 1 -- Open GNS3

Open the project from:

``` text
GNS3_Project_File/
```

### Step 2 -- Start All Devices

Start:

``` text
R1
R2
SW1
SW2
PC-PROD-A
PC-ADMIN-A
PC-PROD-B
PC-ADMIN-B
```

All Cisco devices must be running before the Netmiko scripts are
executed.

### Step 3 -- Configure the PCs

Assign the IP addresses listed in Section 5.

### Step 4 -- Check GNS3 TELNET Information

Update the GNS3 server/VM IP address and TELNET console ports in the
Python scripts.

The TELNET port may be different for each device and may change when the
GNS3 topology is modified.

### Step 5 -- Configure Cisco Devices

Run:

``` text
r1_config.py
r2_config.py
sw1_config.py
sw2_config.py
```

### Step 6 -- Verify Individual Devices

Run:

``` text
r1_verify.py
r2_verify.py
sw1_verify.py
sw2_verify.py
```

### Step 7 -- Test Individual Devices

Run:

``` text
r1_test.py
r2_test.py
sw1_test.py
sw2_test.py
```

### Step 8 -- Verify the Integrated Network

Run:

``` text
network_verify.py
```

### Step 9 -- Perform End-to-End Testing

Run:

``` text
network_test.py
```

## 14. Assumptions

Cisco IOS devices are used in GNS3.
The network consists of R1, R2, SW1 and SW2, plus the required end devices. 

GNS3 is assumed to be available and working before configuration, verification and testing begin.
All required devices are started before Python scripts are executed.
This includes R1, R2, SW1, SW2 and the end devices. 

Python and Netmiko are used for network automation.
Netmiko connects to the Cisco devices through their GNS3 TELNET console ports. 

TELNET connection information is available from GNS3.
The GNS3 VM/server IP and the individual TELNET console ports are assumed to be known and correctly entered into the Python scripts.

The supplied IP addressing scheme is followed.
The project uses:
Production VLAN 18
Administration VLAN 28
Site A: 10.18.1.0/24 and 10.28.1.0/24
Site B: 10.18.2.0/24 and 10.28.2.0/24
R1–R2 link: 10.13.13.0/30 

Production end devices belong to VLAN 18, while Administration end devices belong to VLAN 28. 

Router-to-switch links are 802.1Q trunks, carrying VLAN 18 and VLAN 28 for router-on-a-stick routing. 

Static routing is used between R1 and R2 to provide access to the remote Production and Administration networks. 

The physical port assignments correspond to the supplied GNS3 topology.
The exact port numbers should match what is actually connected in your GNS3 project.


## 15. Requirements

### Software

-   GNS3
-   Cisco IOS router/switch images compatible with GNS3
-   Python 3
-   Netmiko
-   VS Code or another Python IDE
-   GNS3 VM/server where applicable
-   VPCS for end-device simulation
-   Git/GitHub for repository management

### Python package

Install Netmiko with:

``` bash
pip install netmiko
```


## 16. Expected Final Results

A successful implementation should demonstrate:

-   [ ] VLAN 18 exists for Production.
-   [ ] VLAN 28 exists for Administration.
-   [ ] Production PCs are connected to VLAN 18.
-   [ ] Administration PCs are connected to VLAN 28.
-   [ ] Router-to-switch trunks are operational.
-   [ ] R1 subinterfaces are operational.
-   [ ] R2 subinterfaces are operational.
-   [ ] R1 can ping R2 through `10.13.13.0/30`.
-   [ ] R2 can ping R1.
-   [ ] Static routes are present on both routers.
-   [ ] Site A can reach Site B Production where required.
-   [ ] Site A can reach Site B Administration where required.
-   [ ] Verification scripts provide configuration evidence.
-   [ ] Testing scripts provide operational evidence.
-   [ ] The GNS3 project can be reproduced from the submitted files.

------------------------------------------------------------------------

## 17. Troubleshooting

### Netmiko cannot connect

Check:

1.  GNS3 is running.
2.  The device is started.
3.  The GNS3 VM/server is reachable.
4.  The TELNET port is correct.
5.  Username/password settings are correct.
6.  The device is actually listening on the selected console port.

### `configure terminal` is rejected on a switch

Check the prompt.

A Cisco switch should normally be at:

``` text
SW1>
```

or:

``` text
SW1#
```

`configure terminal` requires privileged EXEC mode (`SW1#`).

If an enable password is configured, Netmiko can enter enable mode using
the `secret` value.

### VPCS says `enable` is a bad command

This is normal.

VPCS is not Cisco IOS and does not use:

``` text
enable
configure terminal
```

Configure VPCS directly using commands such as:

``` text
ip <address>/<prefix> <gateway>
show ip
ping <destination>
```

### Ping to the remote PC fails

Troubleshoot in this order:

``` text
PC → Local Gateway
        ↓
R1/R2 → R1/R2
        ↓
Router → Remote Gateway
        ↓
PC → Remote PC
```
 
