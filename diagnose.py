import sys
from collectors.kube_collector import collect_pod_data
from ai.prompt_builder import build_prompt
from ai.openai_client import ask_ai

def main():

    if len(sys.argv) < 3:
        print("Usage: python diagnose.py pod <pod-name> [namespace]")
        return

    resource = sys.argv[1]
    name = sys.argv[2]
    namespace = sys.argv[3] if len(sys.argv) > 3 else "default"

    if resource != "pod":
        print("Currently only pod supported")
        return

    print("\nCollecting Kubernetes diagnostics...\n")

    data = collect_pod_data(name, namespace)

    print("Analyzing with Azure OpenAI...\n")

    prompt = build_prompt(data)
    result = ask_ai(prompt)

    print("========== AI DIAGNOSIS ==========\n")
    print(result)
    print("\n==================================")

if __name__ == "__main__":
    main()
