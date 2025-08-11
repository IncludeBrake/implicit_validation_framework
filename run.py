from orchestrator.graph import create_graph

if __name__ == "__main__":
    result = create_graph().invoke({})
    print("🎯 Final result:", result)
