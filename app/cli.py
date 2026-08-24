from .rag import ask, build_index

def main():
    print(f"Indexed {build_index()} chunks.")
    while True:
        q = input("\nYou: ").strip()
        if q.lower() in {"exit", "quit"}:
            break
        result = ask(q)
        print("\nAssistant:", result["answer"])

if __name__ == "__main__":
    main()
