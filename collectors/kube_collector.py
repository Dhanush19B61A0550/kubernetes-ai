import subprocess

def run(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result.stdout[:12000]   # prevent token overflow

def collect_pod_data(pod_name, namespace="default"):
    data = {}

    data["describe"] = run(f"kubectl describe pod {pod_name} -n {namespace}")
    data["logs"] = run(f"kubectl logs {pod_name} -n {namespace} --tail=200")
    data["events"] = run(f"kubectl get events -n {namespace} --sort-by=.metadata.creationTimestamp | tail -n 30")

    return data
