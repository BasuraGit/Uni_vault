
# Skripte
## Switch
### Allgemeine Konfiguration
```
hostname {SWITCH_NAME}
no ip domain-lookup
enable secret {SECRET}
service password-encryption
banner motd #Zugriff nur fuer Befugte!#
```

```
line console 0
password {LINE_SECRET}
login
logging synchronous
exec-timeout 10 0
exit
```

```
username admin privilege 15 secret Admin123
line vty 0 15
login local
transport input ssh
exit
```
### SSH
```
ip domain-name {DOMAIN_NAME}
crypto key generate rsa general-keys modulus 2048
ip ssh version 2
end
copy running-config startup-config
```
### VLAN
```
vlan 10
name {VLAN1}
vlan 20
name {VLAN2}
vlan 30
name {VLAN3}
vlan 1000
name {NATIVE/MANAGEMENT}
exit
```
### Access Ports
```
interface range {IF_RANGE}
description {NAME}
switchport mode access
switchport access vlan {VLAN_ID}
spanning-tree portfast
spanning-tree bpduguard enable
no shutdown
exit
```
### Trunking
```
interface {IF}
description {DESC}
switchport nonegotiate
switchport mode trunk
switchport trunk native vlan {NATIVE_VLAN_ID}
switchport trunk allowed vlan {VLAN_IDs}
no shutdown
```
### unbenutzte Ports
```
interface range {IF_RANGE}
description Unbenutzt
switchport mode access
switchport access vlan {VLAN_ID}
shutdown
exit
```
### Management Interface
```
interface vlan {VLAN_ID}
description Management
ip address {IP_ADDR} {SUBNET_MASK}
no shutdown
exit
ip default-gateway {DEFAULT_GATEWAY}
```


---
## Router
### Allgemeine Konfiguration
```
hostname {ROUTER_NAME}
no ip domain-lookup
enable secret {SECRET}
service password-encryption
banner motd #Wer das liest is doof!#
```

```
line console 0
password {LINE_SECRET}
login
logging synchronous
exec-timeout {MINUTES}
exit
```

```
username admin privilege 15 secret Admin123
line vty 0 15
login local
transport input ssh
exit
```
### SSH
```
ip domain-name {DOMAIN_NAME}
crypto key generate rsa general-keys modulus 2048
ip ssh version 2
end
copy running-config startup-config
```
### Inter-VLAN-Routing: Zahl hinter dot1Q = VLAN-ID
```
interface g0/0/1.10
description Gateway Verwaltung
encapsulation dot1Q 10
ip address 192.168.10.1 255.255.255.0
no shutdown
exit

interface g0/0/1.20
description Gateway Technik
encapsulation dot1Q 20
ip address 192.168.20.1 255.255.255.0
no shutdown
exit

interface g0/0/1.99
description Gateway Management
encapsulation dot1Q 99
ip address 192.168.99.1 255.255.255.0
no shutdown
exit

interface g0/0/1.1000
description Native VLAN
encapsulation dot1Q 1000 native
no shutdown
exit

interface g0/0/1
description Trunk zu S1
no ip address
no shutdown
exit
```
### Router-Router Verbindung
```
interface g0/0/0
description Link zu R2
ip address 10.0.12.1 255.255.255.252
no shutdown
exit
```
### OSPF
```
router ospf 1
router-id 1.1.1.1
auto-cost reference-bandwidth 10000
passive-interface default
no passive-interface g0/0/0
network 192.168.10.0 0.0.0.255 area 0
network 192.168.20.0 0.0.0.255 area 0
network 192.168.99.0 0.0.0.255 area 0
network 10.0.12.0 0.0.0.3 area 0
exit
```

#### Autonomous System Boundary router(s) (ASBR)
```
! Mit echtem ISP stattdessen: ip route 0.0.0.0 0.0.0.0 <IP des ISP>
ip route 0.0.0.0 0.0.0.0 loopback0
default-information originate
```

#### DR-Wahl, Kosten, Timer
```
interface g0/0/0
ip ospf priority 255
ip ospf cost 50
ip ospf hello-interval 5
ip ospf dead-interval 20
exit
```
