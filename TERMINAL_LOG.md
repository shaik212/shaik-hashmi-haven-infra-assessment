# B0 terminal log

## Before

```text
$ kubectl -n haven describe pod -l app=photo-api
Name:             photo-api-79bbb4455c-mltts
Namespace:        haven
Priority:         0
Service Account:  photo-api
Node:             haven-control-plane/172.20.0.2
Start Time:       Thu, 17 Dec 2026 16:07:05 +0530
Labels:           app=photo-api
                  pod-template-hash=79bbb4455c
Annotations:      <none>
Status:           Running
IP:               10.244.0.5
IPs:
  IP:           10.244.0.5
Controlled By:  ReplicaSet/photo-api-79bbb4455c
Containers:
  photo-api:
    Container ID:   containerd://cbb26aa354d3b0ceeff76720f559e37ad5f242b3a6497389bcb866537e684eb5
    Image:          haven/photo-api:dev
    Image ID:       docker.io/library/import-2026-12-17@sha256:e4b298d6cec6a00e6684e4015e1bac614e2f46c00fd262a7c3f92e5bfd389dff
    Port:           8080/TCP
    Host Port:      0/TCP
    State:          Waiting
      Reason:       CrashLoopBackOff
    Last State:     Terminated
      Reason:       Error
      Exit Code:    137
      Started:      Thu, 17 Dec 2026 16:10:51 +0530
      Finished:     Thu, 17 Dec 2026 16:11:36 +0530
    Ready:          False
    Restart Count:  5
    Liveness:       http-get http://:8080/health delay=5s timeout=1s period=5s successThreshold=1 failureThreshold=3
    Readiness:      http-get http://:8080/health delay=0s timeout=1s period=5s successThreshold=1 failureThreshold=3
    Environment:    <none>
    Mounts:
      /var/run/secrets/kubernetes.io/serviceaccount from kube-api-access-wb59d (ro)
Conditions:
  Type                        Status
  PodReadyToStartContainers   True 
  Initialized                 True 
  Ready                       False 
  ContainersReady             False 
  PodScheduled                True 
Volumes:
  kube-api-access-wb59d:
    Type:                    Projected (a volume that contains injected data from multiple sources)
    TokenExpirationSeconds:  3607
    ConfigMapName:           kube-root-ca.crt
    Optional:                false
    DownwardAPI:             true
QoS Class:                   BestEffort
Node-Selectors:              <none>
Tolerations:                 node.kubernetes.io/not-ready:NoExecute op=Exists for 300s
                             node.kubernetes.io/unreachable:NoExecute op=Exists for 300s
Events:
  Type     Reason     Age                     From               Message
  ----     ------     ----                    ----               -------
  Normal   Scheduled  4m36s                   default-scheduler  Successfully assigned haven/photo-api-79bbb4455c-mltts to haven-control-plane
  Warning  Unhealthy  3m50s (x2 over 4m35s)   kubelet            spec.containers{photo-api}: Readiness probe failed: Get "http://10.244.0.5:8080/health": dial tcp 10.244.0.5:8080: connect: connection refused
  Warning  Unhealthy  3m35s (x6 over 4m30s)   kubelet            spec.containers{photo-api}: Liveness probe failed: HTTP probe failed with statuscode: 404
  Warning  Unhealthy  3m20s (x17 over 4m35s)  kubelet            spec.containers{photo-api}: Readiness probe failed: HTTP probe failed with statuscode: 404
  Normal   Pulled     50s (x6 over 4m35s)     kubelet            spec.containers{photo-api}: Container image "haven/photo-api:dev" already present on machine and can be accessed by the pod
  Normal   Created    50s (x6 over 4m35s)     kubelet            spec.containers{photo-api}: Container created
  Normal   Started    50s (x6 over 4m35s)     kubelet            spec.containers{photo-api}: Container started
  Normal   Killing    35s (x6 over 4m20s)     kubelet            spec.containers{photo-api}: Container photo-api failed liveness probe, will be restarted
```

## After

```text
$ kubectl -n haven describe pod -l app=photo-api
Name:             photo-api-55fcf8c694-9k7zs
Namespace:        haven
Priority:         0
Service Account:  photo-api
Node:             haven-control-plane/172.20.0.2
Start Time:       Thu, 17 Dec 2026 16:14:54 +0530
Labels:           app=photo-api
                  pod-template-hash=55fcf8c694
Annotations:      <none>
Status:           Running
IP:               10.244.0.6
IPs:
  IP:           10.244.0.6
Controlled By:  ReplicaSet/photo-api-55fcf8c694
Containers:
  photo-api:
    Container ID:   containerd://0002522c04436e23449f44eb00af0bb1e05b8d00b7ac44b57c449b9c901be0a8
    Image:          haven/photo-api:dev
    Image ID:       docker.io/library/import-2026-12-17@sha256:e4b298d6cec6a00e6684e4015e1bac614e2f46c00fd262a7c3f92e5bfd389dff
    Port:           8080/TCP
    Host Port:      0/TCP
    State:          Running
      Started:      Thu, 17 Dec 2026 16:14:55 +0530
    Ready:          True
    Restart Count:  0
    Liveness:       http-get http://:8080/healthz delay=5s timeout=1s period=5s successThreshold=1 failureThreshold=3
    Readiness:      http-get http://:8080/ready delay=0s timeout=1s period=5s successThreshold=1 failureThreshold=3
    Environment:    <none>
    Mounts:
      /var/run/secrets/kubernetes.io/serviceaccount from kube-api-access-s59qk (ro)
Conditions:
  Type                        Status
  PodReadyToStartContainers   True 
  Initialized                 True 
  Ready                       True 
  ContainersReady             True 
  PodScheduled                True 
Volumes:
  kube-api-access-s59qk:
    Type:                    Projected (a volume that contains injected data from multiple sources)
    TokenExpirationSeconds:  3607
    ConfigMapName:           kube-root-ca.crt
    Optional:                false
    DownwardAPI:             true
QoS Class:                   BestEffort
Node-Selectors:              <none>
Tolerations:                 node.kubernetes.io/not-ready:NoExecute op=Exists for 300s
                             node.kubernetes.io/unreachable:NoExecute op=Exists for 300s
Events:
  Type     Reason     Age                 From               Message
  ----     ------     ----                ----               -------
  Normal   Scheduled  16m                 default-scheduler  Successfully assigned haven/photo-api-55fcf8c694-9k7zs to haven-control-plane
  Normal   Pulled     16m                 kubelet            spec.containers{photo-api}: Container image "haven/photo-api:dev" already present on machine and can be accessed by the pod
  Normal   Created    16m                 kubelet            spec.containers{photo-api}: Container created
  Normal   Started    16m                 kubelet            spec.containers{photo-api}: Container started
  Warning  Unhealthy  16m                 kubelet            spec.containers{photo-api}: Readiness probe failed: Get "http://10.244.0.6:8080/ready": dial tcp 10.244.0.6:8080: connect: connection refused
  Warning  Unhealthy  14m (x24 over 16m)  kubelet            spec.containers{photo-api}: Readiness probe failed: HTTP probe failed with statuscode: 503
```
