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

## Info - Hypervisor High-Level Architecture
![hypervisor](HypervisorHighLevelArchitecture.png)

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

## Info - Container Runtime
<pre>
- is a low-level software, that depends on the Linux Kernel Container feature i.e Namespace and Control Groups
- Container Runtimes helps us manage Container Images & Containers
- they are not so user-friendly, hence end-user like us normally don't use Container Runtimes
- examples
  - cRun
  - runC
  - CRI-O
</pre>

## Info - Container Engine
<pre>
- is a high-level software, that depends on Container Runtimes to manage Images and Containers
- it is very end-user friendly, without knowing Linux kernels internals one can still use Container Engine
  and manage Images and Container with ease
- examples
  - Docker
    - depends on Containerd which in-turn depends on runC Container Runtime
    - is an interface developed by Docker team to interact with runC
  - Podman
    - depends on CRI-O Container Runtime
</pre>

## Info - Docker Overview
<pre>
- is developed in Golang by an organization called Docker Inc
- comes in 2 flavors
  1. Docker Community Edition - Docker CE ( opensource )
  2. Docker Enterprise Edition - Docker EE ( requires license )
- Docker follows client/server architecture
  - docker - client tool
  - dockerd - is the server tool that runs as a service in the background
</pre>

## Info - Docker Image
<pre>
- is a blueprint/template of a Containers
- all the tools required on the
Install Docker containers can be packaged as a Docker Image
- Container instances are created using the Docker Image
- Docker Image => has one application and all its dependencies ( libraries, etc., )
- Docker Images are conservatively built, hence don't expect all the Linux tools to be pre-installed
</pre>

## Info - Docker Container
<pre>
- is an instance of Docker Image
- each container gets one or more Network Card(s) and one or IP addresses ( Private IP )
- each container also gets a port range of 0-65535
- each container also gets a file system like any Operating System
</pre>

## Info - Docker High-Level Architecture
![docker](DockerHighLevelArchitecture.png)

## Info - Installing Docker CE in Ubuntu
```
# Add Docker's official GPG key:
sudo apt update
sudo apt install ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/debian/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc

# Add the repository to Apt sources:
sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
Types: deb
URIs: https://download.docker.com/linux/debian
Suites: $(. /etc/os-release && echo "$VERSION_CODENAME")
Components: stable
Architectures: $(dpkg --print-architecture)
Signed-By: /etc/apt/keyrings/docker.asc
EOF

sudo apt update

sudo apt install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin -y

sudo systemctl enable docker
sudo systemctl start docker

sudo usermod -aG docker $USER
newgrp docker
docker --version
docker info
docker images
```

## Lab- Finding docker version details
```
docker --version
docker info
```

<img width="1920" height="1200" alt="image" src="https://github.com/user-attachments/assets/aafc9fba-b98f-4bc4-9fdd-ea6ea2004726" />
<img width="1920" height="1200" alt="image" src="https://github.com/user-attachments/assets/c53e34b2-35b8-4fdd-8f22-e9be5d5976ff" />

Troubleshooting permission denied error
```
id
newgrp docker
id
docker info
```

## Lab - Listing docker images in the local docker registry
```
docker images
```
<img width="1920" height="1200" alt="image" src="https://github.com/user-attachments/assets/c2a2fca8-db85-4e66-9ff3-185761808c62" />


## Lab - Downloading docker image from Docker Hub Remote Registry to your Docker Local Registry
```
docker images
docker pull tektutor/spring-ms:1.0
docker images
```
<img width="1920" height="1200" alt="image" src="https://github.com/user-attachments/assets/43258541-8eed-42b5-9d09-37c9e2f6a6fa" />

## Lab - Creating a container and running it in the background
Kindly replace 'jegan' with your name to avoid naming conflict
```
docker run -dit --name jegan-ubuntu1 --hostname jegan-ubuntu1 ubuntu:latest /bin/bash
docker run -dit --name jegan-ubuntu2 --hostname jegan-ubuntu2 ubuntu:latest /bin/bash

docker ps
```
<img width="1920" height="1200" alt="image" src="https://github.com/user-attachments/assets/3275f1bc-a653-4b2b-9e35-1274e091b94a" />

Note
<pre>
dit - background/daemon interactive terminal
jegan-ubuntu1 - is the name of the container
jegan-ubuntu1 - is the hostname of the container
ubuntu:latest - is the name of the container image, latest is the tag/version of the image
/bin/bash - we would to launch a bash terminal and run it as the default application inside the container
</pre>

## Lab - Stopping a running container
```
docker ps
docker stop jegan-ubuntu1
docker ps
```

## Lab - Starting a exited container
```
docker ps -a
docker start jegan-ubuntu1
docker ps
```
<img width="1920" height="1200" alt="image" src="https://github.com/user-attachments/assets/a4873c73-a86d-40d5-b14a-61603abe0df3" />

## Lab - Stopping and Starting multiple containers with a single command
```
docker stop jegan-ubuntu1 jegan-ubuntu2
docker ps -a
docker start jegan-ubuntu1 jegan-ubuntu2
```
<img width="1920" height="1200" alt="image" src="https://github.com/user-attachments/assets/2b89a17d-aa4c-4d8b-b1d8-9f4818327018" />

## Lab - Finding docker image details
```
docker images | grep ubuntu
docker image inspect ubuntu:24.04
```
<img width="1920" height="1200" alt="image" src="https://github.com/user-attachments/assets/81f99e8f-7eb2-4e75-a07e-f2dc5185c10b" />
<img width="1920" height="1200" alt="image" src="https://github.com/user-attachments/assets/a2394042-0018-4dc3-ab26-ae9ec26cc843" />

## Lab - Pulling Podman images
```
podman --version
podman info
podman pull docker.io/nginx:latest
podman images
```

## Lab - Creating a container using Podman
```
podman run -dit --name c1 --hostname c1 docker.io/nginx:latest /bin/bash
podman ps
```

## Lab - Getting inside container shell
```
# Getting inside a running container and opening a shell
docker exec -it c1 /bin/bash
hostname -i
exit
```

## Lab - Finding IP address of a container
```

docker inspect c2
docker inspect -f {{.Networkings.}} c2
docker inspect c2 | grep IPA
```

## Lab - Renaming a container
```
docker ps
docker rename c2 jegan-ubuntu2
docker ps 
```
<img width="1920" height="1200" alt="image" src="https://github.com/user-attachments/assets/45713ea4-ab87-4eda-94fd-651871ae5da7" />


## Lab - Deleting containers
```
# Deleting container gracefully
docker ps
docker stop jegan-ubuntu1
docker rm jegan-ubuntu1

# Deleting container forcibly
docker rm -f jegan-ubuntu2

docker ps
```

<img width="1920" height="1200" alt="image" src="https://github.com/user-attachments/assets/7764c310-cbb1-4593-8843-d1f680f8a1a0" />

## Lab - Setting up a Load Balancer with nginx docker image
Let's create 3 web server containers, replace 'jegan' with your name
```
docker run -d --name jegan-web1 --hostname jegan-web1 nginx:latest
docker run -d --name jegan-web2 --hostname jegan-web2 nginx:latest
docker run -d --name jegan-web3 --hostname jegan-web3 nginx:latest
```

Let's create a load-balancer container, replace 8001 with some available port your the ubuntu server
```
docker run -d --name jegan-lb --hostname jegan-lb -p 8001:80 nginx:latest
```

List and see if all 4 containers are running
```
docker ps | grep jegan
```

Now, find the nginx.conf in the lb container
```
docker exec -it jegan-lb /bin/bash
cd /etc/nginx
cat nginx.conf

exit
```

Find the IP addresses of your web server containers
```
docker inspect jegan-web1 | grep IPA
docker inspect jegan-web2 | grep IPA
docker inspect jegan-web3 | grep IPA
```

Copy the nginx.conf from the lb container to the local machine to configure it to work like a LoadBalancer
```
cd ~
docker cp jegan-lb:/etc/nginx/nginx.conf .
cat nginx.conf
```
Kindly update the nginx.conf file with your jegan-web1, jegan-web2 and jegan-web3 container IPs as shown below
<img width="1920" height="1200" alt="image" src="https://github.com/user-attachments/assets/ce48ae22-e115-444b-bac8-ba98060343c0" />

To apply the config changes on the loadbalancer container, we need to restart it
```
docker restart jegan-lb
docker ps
```

Let's customize the web server html pages to identify which web server responded to us
```
cd ~
echo "Server 1" > index.html
docker cp index.html jegan-web1:/usr/share/nginx/html/index.html

echo "Server 2" > index.html
docker cp index.html jegan-web1:/usr/share/nginx/html/index.html

echo "Server 3" > index.html
docker cp index.html jegan-web1:/usr/share/nginx/html/index.html
```

We can test the load balancer setup from the firefox web browser on your lab machine
```
http://localhost:8001
```

Checking loadbalancer container logs
```
docker logs jegan-lb
```
<img width="1920" height="1200" alt="image" src="https://github.com/user-attachments/assets/a62ec96c-06ca-4250-be89-d99b82bcb712" />
<img width="1920" height="1200" alt="image" src="https://github.com/user-attachments/assets/04828987-0ad7-487e-9879-e8f2901dbe07" />
<img width="1920" height="1200" alt="image" src="https://github.com/user-attachments/assets/84c16250-af9e-4609-8241-d21d79f51caf" />

## Lab - Volume Mounting
```
mkdir -p ~/nginx
docker run -d --name jegan-nginx1 --hostname jegan-nginx1 -v ~/nginx:/usr/share/nginx/html nginx:latest
echo "Nginx Web Server works !" > ~/nginx/index.html
docker inspect jegan-nginx1 | grep IPA
curl http://172.17.0.2:80
echo "Nginx works !" > ~/nginx/index.html
curl http://172.17.0.2:80
```
