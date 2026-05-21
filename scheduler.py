from kubernetes import client, config, watch
from kubernetes.client.rest import ApiException
import subprocess

# Load kube config
config.load_kube_config()

# Kubernetes API
v1 = client.CoreV1Api()

print("✅ Intelligent Scheduler Started")
print("👀 Watching pending pods...\n")


# Function to fetch node metrics
def get_node_metrics():

    metrics = {}

    try:

        output = subprocess.check_output(
            ["kubectl", "top", "nodes", "--no-headers"]
        ).decode("utf-8")

        lines = output.strip().split("\n")

        for line in lines:

            parts = line.split()

            node_name = parts[0]

            cpu = parts[1]
            memory = parts[3]

            # Remove units
            cpu_value = int(cpu.replace("m", ""))

            memory_value = int(
                memory.replace("Mi", "").replace("Gi", "000")
            )

            metrics[node_name] = {
                "cpu": cpu_value,
                "memory": memory_value
            }

    except Exception as e:
        print("❌ Metrics Error:", e)

    return metrics


# Function to select best node
def select_best_node(metrics):

    best_node = None
    best_score = float("inf")

    for node, values in metrics.items():

        cpu = values["cpu"]
        memory = values["memory"]

        # Score calculation
        score = cpu + memory

        print(f"\n📊 Node: {node}")
        print(f"CPU: {cpu}m")
        print(f"Memory: {memory}Mi")
        print(f"Score: {score}")

        # Lower score = better node
        if score < best_score:

            best_score = score
            best_node = node

    return best_node


# Watch pods
w = watch.Watch()

for event in w.stream(v1.list_pod_for_all_namespaces):

    pod = event['object']

    pod_name = pod.metadata.name
    namespace = pod.metadata.namespace
    phase = pod.status.phase
    scheduler_name = pod.spec.scheduler_name
    node_name = pod.spec.node_name

    # Only pending pods
    if (
        phase == "Pending"
        and scheduler_name == "intelligent-scheduler"
        and node_name is None
    ):

        print(f"\n🟡 Pending Pod Detected: {pod_name}")

        try:

            # Fetch metrics
            metrics = get_node_metrics()

            print("\n📈 Cluster Metrics:")
            print(metrics)

            # Select best node
            selected_node = select_best_node(metrics)

            print(f"\n✅ Best Node Selected: {selected_node}")

            # Create target
            target = client.V1ObjectReference(
                api_version="v1",
                kind="Node",
                name=selected_node
            )

            # Metadata
            meta = client.V1ObjectMeta(name=pod_name)

            # Binding body
            body = client.V1Binding(
                target=target,
                metadata=meta
            )

            # Bind pod
            v1.create_namespaced_binding(
                namespace=namespace,
                body=body,
                _preload_content=False
            )

            print(f"🚀 Pod {pod_name} assigned to {selected_node}\n")

        except ApiException as e:

            if e.status == 409:
                print("⚠️ Pod already assigned")

            else:
                print("❌ API Error:", e)

        except Exception as e:
            print("❌ Error:", e)