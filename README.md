# Red Hat Openshift 30 Nov to 4th Dec 2026

## Server 1
![server1](server1.png)

## Server 2
![server2](server2.png)

## Check if all the tools are accessible to you ( Terminal )
```
docker --version
kubectl version
oc version

cat ~/openshift.txt

# Server 1 ( 192.168.2.201 )
oc login -u kubeadmin -p AR3IT-vpADW-fPNeV-pfTxP https://api.ocp4.palmeto.org:6443 --insecure-skip-tls-verify=true

# Server 2 ( 192.168.2.202 )
oc login -u kubeadmin -p svLca-YIuun-vBRV6-r35nG https://api.ocp4.palmeto.org:6443 --insecure-skip-tls-verify=true

oc get nodes
```

## Post Assessment Link
<pre>
https://forms.cloud.microsoft/r/birW952eHJ
</pre>
 

## Feedback Link
<pre>
https://forms.cloud.microsoft/r/GNiwt2cy3y
</pre>
