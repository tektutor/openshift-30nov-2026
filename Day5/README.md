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

## Lab - Policy with multiple rules

Let's create some pods
```
oc run admin --image=registry.access.redhat.com/ubi9/ubi-minimal \
  --labels=app=admin -n jegan -- sleep infinity

oc new-project jegan-qa
oc run tester --image=registry.access.redhat.com/ubi9/ubi-minimal \
  --labels=app=tester -n jegan-qa -- sleep infinity
oc run intruder --image=registry.access.redhat.com/ubi9/ubi-minimal \
   --labels=app=intruder -n jegan-qa -- sleep infinity


oc project jegan
oc delete networkpolicy allow-frontend-to-web
```

Let's write some new network policies
```
cat > multi-rule-policy.yml <<'EOF'
# Ingress for web: two rules, combined with OR
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: web-ingress-rules
  namespace: jegan
spec:
  podSelector:
    matchLabels:
      app: web
  policyTypes:
  - Ingress
  ingress:
  # Rule 1: frontend OR admin pods in this project, port 8080
  - from:
    - podSelector:
        matchLabels:
          app: frontend
    - podSelector:
        matchLabels:
           app: admin
    ports:
    - protocol: TCP
      port: 8080
  # Rule 2: only tester pods in the jegan-qa project (AND)
  - from:
    - namespaceSelector:
        matchLabels:
          kubernetes.io/metadata.name: jegan-qa
      podSelector:
        matchLabels:
          app: tester
    ports:
    - protocol: TCP
      port: 8080
---
# Egress for frontend: it may reach web and DNS only
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: frontend-egress-rules
  namespace: jegan
spec:
  podSelector:
    matchLabels:
      app: frontend
  policyTypes:
  - Egress
  egress:
  # Rule 1: web pods on 8080
  - to:
    - podSelector:
        matchLabels:
          app: web
    ports:
    - protocol: TCP
      port: 8080
  # Rule 2: Cluster DNS
  - to:
    - namespaceSelector:
       matchLabels:
         kubernetes.io/metadata.name: openshift-dns
    port:
    - protocol: UDP
      port: 5353
    - protocol: TCP
      port: 5353
EOF
```

Apply it
```
oc apply --dry-run=client -f multi-rule-policy.yml
oc apply -f multi-rule-policy.yml
```

Test it
```
URL=http://web.jegan.svc:8080
T='-s -o /dev/null -w %{http_code}\n -m 3'

oc exec -n jegan frontend    -- curl $T $URL # 200 (rule 1)
oc exec -n jegan admin       -- curl $T $URL # 200 (rule 1)
oc exec -n jegan other       -- curl $T $URL # 000 (no rule)
oc exec -n jegan-qa tester   -- curl $T $URL # 200 (rule 2)
oc exec -n jegan-qa intruder -- curl $T $URL # 000 ( correct project, wrong label )

oc exec -n jegan  frontend   -- curl $T https://www.redhat.com  # 000 (egress blocked)
```

## Lab - Allow all policy
```
cat > allow-all.yml <<'EOF'
# Allow all incoming traffic to every pod in the project
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-all-ingress
  namespace: jegan
spec:
  podSelector: {}
  policyTypes:
  - Ingress
  ingress:
  - {}
---
# Allow all outgoing traffic from every pod in the project
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-all-egress
  namespace: jegan
spec:
  podSelector: {}
  policyTypes:
  - Egress
  egress:
  - {}
EOF
```

Apply and test it
```
oc apply --validate=strict -f allow-all.yml

oc exec -n jegan other -- curl -s -o /dev/null -w "%{http_code}\n" -m 3 http://web.jegan.svc:8080 #200
oc exec -n jegan-qa intruder -- curl -s -o /dev/null -w "%{http_code}\n" -m 3 http://web.jegan.svc:8080 # 200
oc exec -n jegan frontend -- curl -s -o /dev/null -w "%{http_code}\n" -m 3 http://web.jegan.svc:8080 # 200 or 301
```

## Lab - Allow traffic from one namespace
```
cat > allow-from-specific-namespace.yml <<'EOF'
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-from-jegan-qa
  namespace: jegan
spec:
  podSelector: {}
  policyTypes:
  - Ingress
  ingress:
  - from:
    - namespaceSelector:
        matchLabels:
          kubernetes.io/metadata.name: jegan-qa
EOF
```

Apply and test it
```
oc apply --validate=strict -f allow-from-specific-namespace.yml

oc new-project jegan-dev
oc run outsider --image=registry.access.redhat.com/ubi9/ubi-minimal \
  -n jegan-dev -- sleep infinity
oc project jegan

# Make sure you delete the existing allow all ingress and egress
oc delete networkpolicy allow-all-ingress allow-all-egress -n jegan

U=http://web.jegan.svc:8080
oc exec -n jegan-qa tester -- curl -s -o /dev/null -w "%{http_code}\n" -m 3 $U # 200
oc exec -n jegan-qa intruder -- curl -s -o /dev/null -w "%{http_code}\n" -m 3 $U # 200
oc exec -n jegan-dev outsider -- curl -s -o /dev/null -w "%{http_code}\n" -m 3 $U # 000

```

