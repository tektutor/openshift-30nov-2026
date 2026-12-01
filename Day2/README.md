# Day 2

## Info - Container Orchestration Platform Overview
<pre>
- the main motivation to use Container Orchestration Platform is High Availability features
- it provides in-built
  - monitoring
  - load-balancing
  - scale up/down
  - rolling update
  - rollback
  - ways to expose your explain to internal applications or for external access
  - ways to integrate multiple services
  - self-healing your applications
  - CI/CD
- examples
  - Docker SWARM
  - Kubernetes
  - Red Hat Openshift
  - eks
  - aks
  - Rancher
  - ROSA
  - ARO
</pre>

## Info - Docker SWARM
<pre>
- Docker Inc's native Container Orchestration Platform
- it only support Docker containerized application workloads
- it is very easy to setup & learn
- very light-weight and friendly
- ideal for learning, Dev/QA environment
- not production-grade
</pre>

# Info - Kubernetes
<pre>
- This is a robust Container Orchestration Platform from Google
- Developed in Golang and used within Google in the name borg
- After several years of use within Google, they donated the project to Cloud Native Cloud Foundation (CNCF),
  hence Kubernetes has become an opensource project ever since
- it is primarily command-line only
- it works as a cluster of many servers, and each server is called as a Node
- there are two types of Nodes
  1. Master
  2. Worker
- Control Plane Components only runs in the master node
  1. API Server
  2. etcd key/value datastore
  3. Scheduler
  4. Controller Managers ( Collection of many controllers )
- Control Plane components is the one which provide the Container Orchestration Platform features
- Control Plane managed user applications running on Worker nodes
- Optionally, master nodes can also be configured to run user applications
- Application are deployed as Pods
- Pod - is a logical grouping of related containers
- Pod - can have one or more containers  
- Depending on the type of application, there are different types of Controller to manage those application Pods
- These are different types of applications that can be deployed in Kubernetes
  - Stateless applications
  - Stateful applications
  - Application that handles One time activity
  - Application that handles recurring activity
  - Application that runs one instance per Node
- Kubernetes provides certain features to extend Kubernetes API and/or Kubernetes itself
  - We can add our own Custom Resource by creating a YAML ( Custom Resource Definition [CRD] )
  - We can implement Custom Controllers to manage our Custom Resources
  - Kubernetes Operators - Combination of one or more Custom Resources(CR) + Custom Controllers 
</pre>

# Info - Red Hat Openshift
<pre>
- is Red Hat's distribution of Kubernetes
- is an Enterprise Licensed project
- Openshift is developed on top of Google opensource Kubernetes with many additional useful features
- Openshift support pretty much all the features of Kubernetes + many addition features
- Openshift add the below features on top of Kubernetes
  - User Management
  - Web Console
  - Internal Image Registry
  - Project
  - Route
  - S2I ( Deploying application from Source code )
  - BuildConfig
  - Build
  - ImageStream ( Folder inside Internal Container Registry that stores several version of one type of Container Image )
- Differences between Kubernetes & Openshift
  - Kubernetes is lenient when it comes to security
  - Openshift is strict in terms of security, it enforces the best practices are followed
  - In Kubernetes Master & Workers Nodes
    - we can install any Linux distribution ( Ubuntu, Fedora, RHEL, SUSE, etc., )
    - Kubernetes supports any Container Runtime that implements CRI (Container Runtime Interface)
  - In Openshift Master Node
    - Only Red Hat Enterprise Core OS (RHCOS) operating system is supported
  - In Openshift Worker Node
    - Either Red Hat Enterprise Linux ( RHEL ) or RHCOS can be installed, however RHCOS is recommended
  - RHCOS
    - is a immutable OS that enforces most best practices are followed
    - ports from 0-1024 are reserved for Openshift's internal use, hence our applications can't these ports
    - some folders are considered read-only in RHCOS, for example /var, /bin, /usr/bin, etc.,
    - all applications are allowed to run as non-root only, only some special applications are allowed to run as
      root user
    - only rootless container images must be used to deploy regular user applications
</pre>

## Info - Pod
<pre>
- is a logical group of multiple containers
- applications in Kubernetes & Openshift are deployed as Pods
- Pod is the smallest unit that can be deployed within K8s & Openshift
- Pod is a YAML stored in the etcd database
</pre>

## Info - ReplicaSet
<pre>
- In case the Pod is running a stateless application, then ReplicaSet is used to capture
  - how many Pod instances should be running
  - which container image must be used to deploy the user-application
- Replicaset is a YAML file or resource stored in etcd database
</pre>

## Info - Deployment
<pre>
- In case of Stateless application, Deployment is used to capture
  - name of the application
  - Desired number of Pod that be created & running
- this is a YAML file or resource stored in the etcd database
</pre>

## Info - DaemonSet
<pre>
- it is a YAML file or resource stored in the etcd database
- this type of application will create one pod per node
- this is useful to deploy system pods that does some special activities like
  - supporting service discovery ( coredns )
  - collecting performance metrics ( prometheus )
  - providing load-balancing of Pods ( kube-proxy )
- regular user-applications will almost never require or use this type of applications
</pre>

## Info - StatefulSet
<pre>
- it is a YAML file or resource stored in etcd database
- this is used to deploy stateful applications
  - for example
    - to deploy a cluster of mysql pods
</pre>

## Info - Job
<pre>
- is a YAML resource stored in etcd database
- it is useful to deploy application pods that does some one-time activities and stop ( marks as Completed )
- example
  - taking backup of etcd database
</pre>

## Info - CronJob
<pre>
- is a YAML resoure stored in etcd database
- it is useful to deploy applications that runs in recurring fashion to do a one-time activity
  - for example
    - Taking etcd database backup every Friday mid-night
</pre>

## Info - API Server
<pre>
- is one of the critical components in Control Plane
- it is heart and brain of Kubernetes & Openshift
- all the control plane components they only talk to API Server
- so communication among other components happens only via API Server
- API Server is called so because it has
  - REST APIs for every type of features supported by Kubernetes/Openshift
- API Server is the only component that has access to etcd database
- ApI Server runs as a Pod in all master nodes
</pre>

## Info - etcd database
<pre>
- it is a distributed key/value database 
- it is an independent opensource project, that is used by Kubernetes & Openshift
- it normally works as a cluster of etcd databases, that knows how to synchronize data from a set of etcd db instances
- runs as a Pod in all master nodes
</pre>

## Info - Scheduler
<pre>
- is a Pod that runs in all master node
- it is one of the Control plane component
- scheduler is responsible to identify a node where a new Pod can run
- scheduler will send recommendations on where a new Pod can be deployed to API Server via REST call
- Scheduler gets an event notifications whenever
  - new pods are created
  - pod is deleted
  - pod is updated, etc.,
</pre>

## Info - Controller Managers 
<pre>
- is a Pod that runs in all master node
- it is one of the Control Plane component
- it is a collection of many Controllers
  - Deployment Controller
  - ReplicaSet Controller
  - StatefulSet Controller
  - DaemonSet Controller
  - Endpoint Controller
  - Job Controller
  - CronJob Controller
  - Ingress Controller
- controllers are system applications that has unrestricted access
  to certain type of resources running anywhere in the Kubernetes/Openshift cluster
- each Controller manages one type of resource
  - for example
    - Deployment manages ReplicaSet using Deployment (YAML) as the input
    - ReplicaSet Controller manages Pods using ReplicaSet(YAML) as the input
</pre>

# Info - Openshift Cluster Overview
<pre>
- Cluster is a group of many Servers/machines (node)
- Each Node is a Linux machine
- We need to create atleast 3 masters and any number of worker nodes
- together all the master nodes and worker nodes forms the Cluster
</pre>

# Lab - Login to your Openshift cluster form CLI
```
# Server 1
oc login -u kubeadmin -p AR3IT-vpADW-fPNeV-pfTxP https://api.ocp4.palmeto.org:6443 --insecure-skip-tls-verify=true

# Server 2
oc login -u kubeadmin -p svLca-YIuun-vBRV6-r35nG https://api.ocp4.palmeto.org:6443 --insecure-skip-tls-verify=true
```

## Lab - Listing the nodes in your Openshift cluster
```
oc get nodes
oc get nodes -o wide
```

## Lab - Finding more details about a node
```
oc describe node/master01.ocp4.palmeto.org
oc describe node/master02.ocp4.palmeto.org
oc describe node/master03.ocp4.palmeto.org
oc describe node/worker01.ocp4.palmeto.org
oc describe node/worker02.ocp4.palmeto.org
oc describe node/worker03.ocp4.palmeto.org
```

## Lab - Find you have logged in as what user
```
oc whoami
```

## Lab - Finding the API Server REST endpoint url
```
oc whoami --show-server
```

## Lab - Finding the Openshift webconsole url
```
oc whoami --show-console
```

## Lab - Creating a new project in Openshift
Replace 'jegan' with your name
```
oc new-project jegan
```

## Lab - Listing all projects in Openshift
```
oc get projects
oc get project
```

## Lab - Switching between projects
```
oc project default
oc project jegan
```

## Lab - Finding the current active project
```
oc project
```

## Lab - Deleting a project ( Kindly ensure you are only deleting your project )
When project is delete, all the resources under project automatically, there is no
way to recover it once deleted.
```
oc delete project jegan
```

## Lab - Deploying nginx web server in imperative style 
```
oc project jegan
oc create deploy nginx --image=image-registry.openshift-image-registry.svc:5000/openshift/bitnami-nginx:1.25 --replicas=3
```

List the deployments in your project
```
oc get deployments
oc get deployment
oc get deploy
```

List the replicasets in your project
```
oc get replicasets
oc get replicaset
oc get rs
```

List all the pods in your project
```
oc get pods
oc get pod
oc get po
```

List multiples resource with one command
```
oc get deploy,rs,po
```

## Lab - Using explain to find details about any Kubernetes/Openshift resource
```
oc project jegan
oc explain deployment
oc explain replicaset
oc explain pod
```

## Lab - Finding more details about deployment, replicaset and pods ( Useful while troubleshooting )
```
oc describe project/jegan
oc describe deploy/nginx
oc describe rs/nginx-78667dbbbb
oc describe po/nginx-78667dbbbb-lgf2b
```

## Lab - Finding the IP address and the node where your pods are running
```
oc project jegan
oc get pods -o wide
```
## Lab - Looking into pod logs
```
oc project jegan
oc logs pod/nginx-78667dbbbb-lgf2b
```

## Lab - Getting inside a pod shell
```
oc rsh deploy/nginx
exit

oc exec -it pod/nginx-78667dbbbb-lgf2b -- /bin/bash
hostname
hostname -i
ls
exit
```

## Info - Service
<pre>
- Service exposes the application externally or internally
- Service represents a group of load-balanced pods from a single deployment/application
- LoadBalancing of the pods is supported/taken care by Kuberentes/Openshift kube-proxy
- Every service gets a stable name and IP addresses, which will never change unless deleted
</pre>

## Creating an internal ClusterIP service for nginx deployment
```
oc project jegan
oc get deploy
oc expose deploy/nginx --type=ClusterIP --port=8080

oc get services
oc get service
oc get svc

oc describe svc/nginx

# Testing the internal service, we need to deploy a test pod
oc create deploy hello --image=image-registry.openshift-image-registry.svc:5000/openshift/hello:1.0

oc get pods

# Get inside the hello test pod that has curl installed in it
oc rsh deploy/hello
curl http://nginx:8080
curl http://<service-name>:<service-port>
exit
```

## Demo - Getting inside a node shell
```
oc debug node/worker01.ocp4.palmeto.org
chroot /host

crictl images
crictl ps

hostname
hostname -i
ls
exit
```

## Lab - Port forward
```
# Terminal 1
oc port-forward pod/nginx-f58b88bc4-jzv59 9080:8080

# Terminal 2
curl http://localhost:9080

# Once you have tested, go back to Terminal 1 and hit Ctrl +C to stop
```
