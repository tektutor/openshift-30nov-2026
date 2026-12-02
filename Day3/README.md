# Day 3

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

