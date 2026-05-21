# Intelligent Kubernetes Scheduler for Optimized Resource Allocation

## Overview

This project implements an Intelligent Kubernetes Scheduler capable of optimizing workload distribution in distributed Kubernetes environments using real-time CPU and memory utilization metrics.

The proposed scheduler improves cluster balancing, resource optimization, and fault tolerance compared to the default Kubernetes scheduler.

The project demonstrates concepts of:

- Distributed Systems
- Kubernetes Scheduling
- Container Orchestration
- Fault Tolerance
- Self-Healing Infrastructure
- Resource Optimization
- Cloud-Native Computing

---

# Features

- Custom Kubernetes Scheduler
- CPU-aware Scheduling
- Memory-aware Scheduling
- Intelligent Pod Placement
- Multi-node Kubernetes Cluster
- Dynamic Workload Distribution
- Fault Tolerance
- Self-Healing Demonstration
- Terminal-based Cluster Monitoring

---

# Technologies Used

| Technology | Purpose |
|---|---|
| Docker | Containerization |
| Kubernetes | Container Orchestration |
| Minikube | Local Kubernetes Cluster |
| Python | Scheduler Development |
| kubectl | Kubernetes CLI |
| YAML | Deployment Configuration |

---

# Project Architecture

The workflow of the project:

1. User deploys pods
2. Pods enter pending state
3. Custom scheduler monitors pending pods
4. Metrics Server collects CPU and memory metrics
5. Scheduler analyzes node resources
6. Best worker node selected
7. Pod assigned dynamically
8. Kubernetes handles fault tolerance and self-healing

---

# Prerequisites

Before starting the project, install:

- Docker
- Kubernetes
- Minikube
- kubectl
- Python 3
- pip

---

# Project Structure

```bash
intelligent-scheduler/
│
├── scheduler.py
├── load-deployment.yaml
├── default-deployment.yaml
├── requirements.txt
├── README.md
├── venv/
│
├── images/
│     ├── methodology.png
│     ├── kubernetes_architecture.png
│     ├── docker_architecture.png
│     ├── cpu_comparison.png
│     ├── memory_comparison.png
│     ├── pod_distribution.png
│     ├── fault_tolerance.png