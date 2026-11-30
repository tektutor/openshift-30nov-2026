# Day 1

## Info - Hypervisor Overview
<pre>
- Virtualization Technology
- this allows us to run many OS side by side on the same laptop/desktop/workstation/server
- there are 2 types of Hypervisors
  1. Type 1 -  a.k.a Bare Metal Hypervisors
  - meant for Servers & Workstations
  - examples
    - KVM ( supported in all Linux distros )
    - Hyper-V ( supported in Windows Servers )
    - VMWare vSphere/vCenter
  2. Type 2 -  a.k.a Hosted Hypervsiors
  - meant for Laptops, Desktops & Workstations
  - examples
    - VMWare Workstation ( supported in Windows/Linux )
    - VMWare Fusion ( supported in Mac OS )
    - Oracle VirtualBox ( Supported in Windows, Linux & Mac )
- each VM requires dedicated H/w resources
  - like CPU Cores
  - RAM
  - Storage
- each VM, represents one fully functional Operating System
- each Guest OS that runs within the VM, has its own dedicated OS Kernel
</pre>

## Info - Containerization Overview
<pre>
- is an application virtualization technology
- it is light-weight virtualization
  - because containers don't require dedicated hardware resources unlike VMs
- containers are application process not an Operating System
  - hence, they don't have their OS Hardware resources
  - they don't have their own OS Kernel
- in several ways, containers appears like a Guest OS that runs in a virtual machine
- Containers
  - has its own file system just like Virtual Machines
  - has its own network stack ( 7 OSI Layers )
  - has its own virtual network card ( software defined network card ) just like VM
  - has its own port range ( 0-65535 )
- is a linux technology
- in Linux Kernel
  1. Namespace ( help in isolating one container from others )
  2. Control Groups (CGroups) ( helps in apply resource quota restrictions on container level )
</pre>
