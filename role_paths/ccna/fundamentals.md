# CCNA Networking: Learning by Doing

Role path: CCNA Networking
Method: hands-on practice from Beginner to Advanced
Cost: free tools only
Author: Pradip Pandey

## Why this matters on the job
A junior network engineer proves connectivity with show commands and fixes the first broken layer. CCNA 200-301 v1.1 remains available until 2 February 2027. v2.0 starts 3 February 2027 and adds a 10 percent AI, Network Operations and Management domain with heavier output reading. This path does not claim a CCNA certificate.

## Setup before Tier 1
1. Create a free account and download Packet Tracer from https://www.netacad.com/cisco-packet-tracer or https://skillsforall.com/.
2. Create folder `ccna-labs`.
3. Open a switch CLI and run `enable` then `show version`.
Expected output: the switch prompt shows `#` after enable, and version text appears.

## Tier 1: Beginner (Do It First)

### Exercise 1: Address two PCs
Why it matters: most "network down" tickets are addressing mistakes.
Do this: set PC0 to `192.168.10.10/24` and PC1 to `192.168.10.11/24`. From PC0 run `ping 192.168.10.11`.
Expected output: replies with 0 percent loss.

### Exercise 2: Read interfaces
Why it matters: `show` output is the job.
Do this: on the switch run `show interfaces status` and `show ip interface brief` if the device has an SVI.
Expected output: connected ports show connected.

### Exercise 3: Subnet drill
Why it matters: ACL and VLAN tickets fail when the mask is wrong.
Do this: calculate network, broadcast, and usable hosts for `192.168.10.0/26`. Then do five drills at https://subnettingpractice.com/.
Expected output: network `192.168.10.0`, broadcast `192.168.10.63`, 62 usable hosts.

### Exercise 4: Capture a ping
Why it matters: Wireshark shows whether the packet left the host.
Do this: open a sample capture from https://wiki.wireshark.org/SampleCaptures or capture your own ping. Apply `icmp`.
Expected output: echo request and echo reply are visible.

## Tier 2: Intermediate (Job-Ready Workflows)

### Exercise 1: Two VLANs
Why it matters: access ports left in VLAN 1 are a common finding.
Do this: create VLAN 10 and 20, assign access ports, run `show vlan brief`.
Expected output: ports sit in the intended VLAN.

### Exercise 2: Inter-VLAN routing
Why it matters: hosts in different VLANs need a gateway.
Do this: configure router-on-a-stick subinterfaces and ping across VLANs.
Expected output: cross-VLAN ping succeeds.

### Exercise 3: Broken gateway ticket
Why it matters: the method is identify, gather facts, hypothesise, test, fix, verify, document.
Do this: remove the PC gateway, record the failed ping, restore the gateway.
Expected output: ping fails, then succeeds after the fix.

### Exercise 4: DHCP failure
Why it matters: a missing helper address looks like "the PC has no internet".
Do this: in Packet Tracer, give a PC DHCP, then break the pool or helper and record the APIPA or blank address.
Expected output: the note names pool, relay, or VLAN as the fault.

## Tier 3: Advanced (Senior and Production-Grade Skills)

### Exercise 1: OSPF neighbour
Why it matters: OSPF stuck in ExStart is often MTU mismatch.
Do this: bring up two routers in area 0 and run `show ip ospf neighbor`.
Expected output: state is FULL. If it is not, check area, subnet, hello/dead, auth, and MTU.

### Exercise 2: ACL placement
Why it matters: standard ACLs go near the destination. Extended ACLs go near the source. Every ACL ends with implicit deny.
Do this: place an extended ACL near the source. Test allowed and denied traffic. Run `show access-lists`.
Expected output: denied traffic fails, allowed traffic works, hit counts increase.

### Exercise 3: Output reading
Why it matters: v2.0 asks you to read output, not recite definitions.
Do this: explain every line of `show ip interface brief` and `show ip route` for one router.
Expected output: each interface state and route source is named correctly.

### Exercise 4: Administrative distance check
Why it matters: the router prefers the lowest AD when two sources exist.
Do this: write a table: connected 0, static 1, eBGP 20, EIGRP 90, OSPF 110, RIP 120, iBGP 200. Then add a static route and confirm `show ip route` prefers it over OSPF.
Expected output: the static route appears with AD 1.

### Exercise 5: Campus break-fix
Why it matters: production faults are stacked: VLAN, trunk, gateway, ACL, NAT.
Do this: build a three-VLAN lab, then break one item on purpose. Diagnose with show commands only before changing config.
Expected output: the change note names the broken layer and the verifying command.

## Job tables you use while doing the work

### Command reference
| Task | Commands |
|---|---|
| Health | `show ip interface brief`, `show interfaces status`, `show running-config` |
| VLANs | `show vlan brief`, `show interfaces trunk` |
| Routing | `show ip route`, `show ip route ospf` |
| OSPF | `show ip ospf neighbor`, `show ip ospf interface brief` |
| ACLs | `show access-lists` |
| NAT | `show ip nat translations` |

### OSPF neighbour states
Down, Init, 2-Way, ExStart, Exchange, Loading, Full.

### Junior troubleshooting order
1. PC cannot reach another VLAN: IP, mask, gateway, VLAN, trunk, SVI, routing, ACL.
2. OSPF stuck: timers, area, subnet, auth, passive interface, MTU.
3. ACL blocks legitimate traffic: order, implicit deny, wrong direction.
4. NAT not translating: missing inside/outside or ACL mismatch.

## Best Free Hands-On Learning Resources (Beginner -> Advanced)
- [Cisco Skills for All / Packet Tracer](https://skillsforall.com/): free Packet Tracer access. Direct download page: https://www.netacad.com/cisco-packet-tracer
- [Jeremy's IT Lab](https://www.youtube.com/@JeremysITLab): free CCNA course and Packet Tracer labs.
- [freeCodeCamp networking](https://www.freecodecamp.org/news/tag/networking/): free networking lessons.
- [Wireshark Sample Captures](https://wiki.wireshark.org/SampleCaptures): practice PCAPs.
- [SubnettingPractice](https://subnettingpractice.com/): subnetting drills.
- [freeCodeCamp Learn](https://www.freecodecamp.org/learn): free structured practice.
- [roadmap.sh](https://roadmap.sh/): role roadmaps.

## Lab ramp
Labs 1-2 Beginner, Lab 3 Intermediate, Labs 4-5 Advanced.

## Portfolio rule
Save the `.pkt` file, the show-command screenshots, and one sentence on what the result proves. Do not publish real public IPs or secrets.
