# Day 4

## Info - Openshift S2I
<pre>
- In Kubernetes, to deploy an application we need a Container Image that has our application bundled with all its dependencies
- In Openshift, we can deploy application using Container image just like Kubernetes
- Openshift also supports deploying application from source code, this feature is called S2I ( Source to Image )
- Source 2 Image supports many strategies
  - Docker
  - Source
  - Custom
</pre>

## Info - Openshift S2I Source Strategy
<pre>
- We can provide a github repo url that has some application source code
  - it can be a Dot Net application
  - it can be a Java Spring-Boot or Quarkus application
  - it can be C/C++ application
  - it can be a Python, Golang, PHP, etc.,
  - apart from providing the application source, we need to suggest a Docker Image that has
    the compiler/interpreter, frameworks, dependent libraries, build tool to compile our application into an executable binary
  - based on these inputs, Openshift will create a Pod Container with the Container Image we suggested
    - within that container, Openshift will clone the source code repository
    - it then builds the application source into a respective application binary
    - using that application binary, it will create a Custom Container Image
    - the custom container image that has your application + dependencies will be pushed into Openshift's Internal Registry
    - It then deploys your application using the Custom Docker Image that was pushed into Openshift's Internal Registery
    - It also creates a service of your application deployment
    - You may to create a Route manually to access the application
</pre>

## Lab - Deploying a Java SpringBoot application using S2I docker strategy
```
oc delete project/jegan
oc new-project jegan
oc new-app --name=spring-microservice https://github.com/tektutor/spring-ms.git --strategy=docker

oc expose svc/spring-microservice

oc logs -f bc/spring-microservice

oc get pods
oc get route
curl http://spring-ms-jegan.apps.ocp4.palmeto.org
```

## Info - Try to deploy this DotNet application
<pre>
https://piotrminkowski.com/2025/11/17/running-net-apps-on-openshift/
</pre>


## Lab - Deploy our custom multi-pod python training application
```
oc delete project jegan
oc new-project jegan
cd ~/openshift-30nov-2026
git pull
cd Day4/python-app
oc apply -f s2i-multipod-python-app-deployment.yml
oc start-build training --from-dir=. --follow
oc logs -f bc/training

oc get pods
oc rsh deploy/mysql

# When it prompts for password type root@123
mysql -u root -p
SHOW DATABASES;
USE tektutor;
CREATE TABLE trainings ( id INT NOT NULL, name VARCHAR(300) NOT NULL, PRIMARY KEY(id) );
INSERT INTO trainings ( 1, "Golang Microservices" );
INSERT INTO trainings ( 2, "Advanced Istio Service Mesh with Microservices" );
SELECT * FROM trainings;
exit
exit

oc get route

# Replace the below url with your route url
curl -k https://training-jegan.apps.ocp4.palmeto.org
```

## Lab - Finding the base domain of your openshift cluster
```
oc get dns cluster -o jsonpath='{.spec.baseDomain}'
```

## Lab - Finding the Application domain of your openshift cluster
```
oc get ingresses.config.openshift.io cluster -o jsonpath='{.spec.domain}'
```

## Info - Ingress
<pre>
- is not a service
- is a forwarding rules
- these rules are picked by the Ingress Controller and it configures the Load Balancer with the rules defined in Ingress
- Hence, there are 3 pieces related to an Ingress
  1. Ingress rule ( defined by dev team )
  2. Ingress Controller ( deployed by Platform Engineering Team at the time of installing Openshift )
     - It can be
       - HAProxy Ingress Controller
       - Nginx Ingress Controller
       - F5 Ingress Controller
  3. LoadBalancer ( deployed by Platform Engineering Team at the time of installing Openshift )
     - HAProxy
     - Nginx
     - F5
</pre>


## Lab - Ingress
```
cd ~/openshift-30nov-2026
git pull
cd Day4/ingress
oc delete project jegan
oc new-project jegan
oc apply -f nginx-deploy.yml
oc apply -f hello-deploy.yml
oc apply -f nginx-svc.yml
oc apply -f hello-svc.yml
oc apply -f ingress.yml

oc describe svc/nginx
oc describe svc/hello

oc get pods

oc get ingress
oc describe ingress/tektutor

curl http://tektutor.apps.ocp4.palmeto.org/nginx
curl http://tektutor.apps.ocp4.palmeto.org/hello
```

## Info - External Secrets Operator (ESO)
<pre>
- In order to extract confidential data from Vault to Openshift secrets, Red Hat
  Openshift cluster must have ESO Operator installed by your Openshift Administrators
- It also must be configured, only then the ESO control will be able to convert
  Vault data into an Openshift secret
- We also have to install HashiCorp Vault ( may be an opensource ) to store the credentials
  or any confidential data, that can be extracted into an Openshift secrets
</pre>

## Demo - Configuring the ESO Operator cluster wide

externalsecretsconfig.yaml
<pre>
apiVersion: operator.openshift.io/v1alpha1
kind: ExternalSecretsConfig
metadata:
  name: cluster
  labels:
    app: external-secrets-operator
    app.kubernetes.io/name: cluster
spec:
  controllerConfig:
    networkPolicies:
      - name: allow-egress-to-vault
        componentName: ExternalSecretsCoreController
        egress:
          - ports:
              - port: 8200
                protocol: TCP
</pre>

```
oc create -f externalsecretsconfig.yaml
oc get pods -n external-secrets
oc api-resources | grep -i externalsecrets
```

Install vault
```
helm repo add hashicorp https://helm.releases.hashicorp.com
helm repo update

helm install vault hashicorp/vault \
  --namespace vault --create-namespace \
  --set global.openshift=true \
  --set server.dev.enabled=true \
  --set server.route.enabled=true \
  --set server.route.host="" \
  --set server.image.repository=public.ecr.aws/hashicorp/vault \
  --set injector.enabled=false

# Check it
oc get pods -n vault -w
oc get pods -n vault          # vault-0 should be Running 1/1
oc get svc -n vault           # service "vault" on port 8200
oc get route -n vault         # UI URL

# Fix our route
oc patch route vault -n vault --type=merge \
  -p '{"spec":{"tls":{"termination":"edge","insecureEdgeTerminationPolicy":"Redirect"}}}'

# There should be service in this pattern
http://vault.vault.svc:8200
The format is <service>.<namespace>.svc:<port>

oc exec -n vault vault-0 -- sh -c '
export VAULT_TOKEN=root

vault kv put secret/shop/db username=shopuser password="S3cr3t!2026"

vault policy write shop-read - <<EOF
path "secret/data/shop/*" {
  capabilities = ["read"]
}
EOF

vault auth enable -path=ocp kubernetes

vault write auth/ocp/config \
    kubernetes_host="https://kubernetes.default.svc:443"

vault write auth/ocp/role/shop-app \
    bound_service_account_names=shop-eso \
    bound_service_account_namespaces=shop \
    audience=vault \
    policies=shop-read \
    ttl=20m
'
```

## Lab - Extract values stored from Hashicorp Vault to Openshift secret
```
cd ~/openshift-30nov-2026
git pull
cd Day4/vault-to-secrets
oc apply -f vault-eso-shop.yml
oc get secretstore,externalsecret -n shop
oc get secret shop-db-credentials -n shop
oc extract secret/shop-db-credentials -n shop --to=-
```
