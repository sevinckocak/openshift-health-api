# Containerized Health API on OpenShift

A small Python (Flask) service packaged as a container and deployed on Red Hat OpenShift (Developer Sandbox). I used it to practice the basics of running and operating applications on a container platform: builds, deployments, routes, scaling, self-healing, health probes and rolling updates.

## The service

`GET /health` returns the status and the name of the pod that answered:

```json
{"pod": "health-api-5688d8948d-rjvht", "status": "UP", "time": "2026-12-12T17:05:00"}
```

Returning the pod name makes load balancing between replicas visible.

## Files

| File | Purpose |
|---|---|
| `app.py` | Flask application, listens on port 8080 |
| `requirements.txt` | Python dependencies |
| `Dockerfile` | Container image based on Red Hat UBI 9 with Python 3.11 |

The app listens on 8080 because OpenShift runs containers as a random non-root user, which cannot bind to ports below 1024.

## What I did on OpenShift

1. **Build:** imported the repository with *Import from Git*; OpenShift built the image from the Dockerfile (BuildConfig, build pod).
2. **Deploy:** created a Deployment, a Service and a Route (public HTTPS URL).
3. **Scale:** scaled the Deployment from 1 to 3 replicas. Requests without cookies (`curl`) were spread across the pods; browser requests stayed on one pod because the route uses cookie-based session affinity by default.
4. **Self-healing:** deleted a running pod; the Deployment immediately created a replacement to keep 3 replicas (desired state vs. actual state).
5. **Health probes:** added a readiness probe and a liveness probe on `/health:8080`.
6. **Rolling update:** adding the probes created a new ReplicaSet. New pods started and passed the readiness probe before the old pods were terminated, so the service stayed available during the update (zero downtime).

## Concepts

| Concept | Meaning |
|---|---|
| Project / namespace | Isolated space for an application or team |
| Pod | One or more running containers |
| Deployment | Desired state: which image, how many replicas, how to update |
| ReplicaSet | Keeps the requested number of pods running for one version of the Deployment |
| Service | Stable internal address and load balancing for the pods |
| Route | OpenShift-specific external URL for a Service |
| Readiness probe | Is the pod ready to receive traffic? If not, it gets no requests |
| Liveness probe | Is the pod still alive? If not, it is restarted |

## Related

This is part of my preparation in communication technologies and application infrastructure. See also my [Contact Center VoIP & IVR Lab](https://github.com/sevinckocak/voip-ivr-lab).
