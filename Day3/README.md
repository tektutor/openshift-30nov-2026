# Day 3

## Lab - Cloning TekTutor Training Repository
```
cd ~
git clone https://github.com/tektutor/openshift-30nov-2026.git
cd openshift-30nov-2026
```

## Lab - Launching Openshift webconsole on your Cloud machine web browser
```
cat ~/openshift.txt

oc whoami --show-server

# Right click on the webconsole url and login with 
```

## Lab - Deploying nginx into Openshift in the declarative style
```
oc get is/bitnami-nginx -n openshift

oc create deploy nginx --image=image-registry.openshift-image-registry.svc:5000/openshift/bitnami-nginx:1.25 --replicas=3 --dry-run=client -o yaml

oc create deploy nginx --image=image-registry.openshift-image-registry.svc:5000/openshift/bitnami-nginx:1.25 --replicas=3 --dry-run=client -o yaml > nginx-deploy.yml

oc delete project jegan
oc new-project jegan

oc apply -f nginx-deploy.yml
oc get deploy,rs,po
```

## Lab - Creating a ClusterIP Internal Service for nginx deployment in declarative style
```
oc project jegan
oc get deploy

oc expose deploy/nginx --type=ClusterIP --port=8080 --dry-run=client -o yaml
oc expose deploy/nginx --type=ClusterIP --port=8080 --dry-run=client -o yaml > nginx-clusterip-svc.yml

oc apply -f nginx-clusterip-svc.yml
oc get svc
oc describe svc/nginx
```

## Lab - Creating a route in declarative style
```
oc project jegan
oc expose svc/nginx --dry-run=client -o yaml
oc expose svc/nginx --dry-run=client -o yaml > nginx-route.yml

oc apply -f nginx-route.yml
oc get route

curl http://nginx-jegan.apps.ocp4.palmeto.org/
```

## Lab - Creating external NodePort service in declarative style
```
oc project jegan
oc delete -f nginx-clusterip-svc.yml

oc expose deploy/nginx --type=NodePort --port=8080 --dry-run=client -o yaml
oc expose deploy/nginx --type=NodePort --port=8080 --dry-run=client -o yaml > nginx-nodeport-svc.yml

oc apply -f nginx-nodeport-svc.yml

curl http://worker01.ocp4.palmeto.org:31164
```

## Lab - Creating external LoadBalancer service in declarative style
```
oc project jegan
oc delete -f nginx-nodeport-svc.yml

oc expose deploy/nginx --type=LoadBalancer --port=8080 --dry-run=client -o yaml
oc expose deploy/nginx --type=LoadBalancer --port=8080 --dry-run=client -o yaml > nginx-lb-svc.yml

oc apply -f nginx-lb-svc.yml
oc get svc

curl http://192.168.100.50:8080
curl http://<loadbalancer-service-external-ip>:<service-port>
```

## Info - Persistent Volume (PV)
<pre>
- Persistent Volume is an external storage that can be used by your application
  to persist data externally
- this helps, using Pods as if they are immutable/read-only resources
- this way, even a Pod gets killed or deleted and a new Pod replaces it, the new pod will load the
  data from this Volume and can resume from where the faulty pod left when it crashed
- PV can created from NFS, longhorn, NAS, AWS S3, any other storage cluster/solution
- PV can provisioned manually or dynamically on demand using StorageClass by the Administrators
- PV is always created in the cluster scope, which mean technically any team can use it
</pre>

## Info - Persistent Volume Claim (PVC)
<pre>
- any application that needs external storage, have to ask for it by creating a PVC
- PVC will generally mention
  - is the disk expected from NFS, AWS S3, etc
  - Size of the disk
  - Access Permission
  - Storageclass(optional)
  - Label with specific values ( optional )
- Openshift Storage Controller, will scan the cluster looking for matching PV as per the PVC specifications mentioned
  in the PVC, if storage controller finds a matching PV for a PVC, then it will let the PVC go and claim and use it
</pre>

## Lab - Deploying multipod wordpress and mysql into Openshift using declarative approach
Assuming you have already cloned the TekTutor training repository for this training
```
cd ~/openshift-30nov-2026
git pull
cd Day3/wordpress-with-configmaps-and-secrets

# Before you deploying, ensure the below files are customized
# replace NFS server IP with your server IP in mysql-pv.yml and wordpress-pv.yml
# check the nfs path reserved for you using command showmount -e | grep jegan
# ensure only the correct NFS path is updated in the mysql-pv.yml and wordpress-pv.yml
# replace 'jegan' with your name in the below files
# mysql-pv.yml, mysql-pvc.yml, mysql-deploy.yml wordpress-pv.yml, wordpress-pvc.yml, wordpress-deploy.yml

showmount -e | grep jegan
./deploy.sh
oc get pods
# Look for line in the log ready for connection
oc logs mysql-6dbc55856c-mvckp

# Look for line that says "Installing Wordpress", "Wordpress setup finished"
oc logs wordpress-b796676bf-g8m4v

# In case, your wordpress and/or mysql is not running/working, you need to undeploy.sh, fix the issues in yml files
# and run deploy.sh
```
