# test_precedent.py

from data.precedent_search import LegalPrecedentRetriever

retriever = LegalPrecedentRetriever()

keyword = "arbitration"
results = retriever.combined_search(keyword)

print(f"\n🔍 Top hits for: {keyword}\n")

print("🧠 Lawyer_GPT_India Results:\n")
for r in results["lawyer_gpt"]:
    print(f"Q: {r['question']}\nA: {r['answer']}\n---")

print("📜 Constitution Article Results:\n")
for r in results["constitution"]:
    print(f"Instruction: {r['instruction']}\nOutput: {r['output']}\n---")
