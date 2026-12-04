# Day 5

## Lab - Network Policy
```
oc new-project jegan

# Deploy an application named web
oc create deployment web --image=image-registry.openshift-image-registry.svc:5000/openshift/bitnami-nginx:1.25 --port=8080

# Create an internal clusterip service
oc expose deployment web --port=8080


oc run frontend --image=registry.access.redhat.com/ubi9/ubi-minimal \
  --labels=app=frontend -- sleep infinity

oc run other --image=registry.access.redhat.com/ubi9/ubi-minimal \
  --labels=app=other -- sleep infinity
```

Let's test before adding any network policy ( both frontend pod and other pod should be able to access web application )
```
oc exec frontend -- curl -s -o /dev/null -w "%{http_code}\n" -m 3 http://web:8080
oc exec other    -- curl -s -o /dev/null -w "%{http_code}\n" -m 3 http://web:8080
```

Let's apply network policy to block all incoming traffic to every prod in the project ( network-policy.yml )
<pre>
# Policy 1: block all incoming traffic to every pod in the project
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: deny-all
  namespace: jegan
spec:
  podSelector: {}
  policyTypes:
  - Ingress
---
# Policy 2: let only frontend pods reach web application on port 8080
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-frontend-to-web
  namespace: jegan
spec:
  podSelector:
    matchLabels:
       app: web
  policyTypes:
  - Ingress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          app: frontend
    ports:
    - protocol: TCP
      port: 8080
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-from-openshift-ingress
  namespace: jegan
spec:
  podSelector: {}
  ingress:
  - from:
    - namespaceSelector:
        matchLabels:
          network.openshift.io/policy-group: ingress
</pre>

Apply it
```
oc apply -f network-policy.yml
```
Let's verify 
```
oc exec frontend -- curl -s -o /dev/null -w "%{http_code}\n" -m 3 http://web:8080 # 200
oc exec other    -- curl -s -o /dev/null -w "%{http_code}\n" -m 3 http://web:8080 # 000 should timeout after 3 seconds

```
