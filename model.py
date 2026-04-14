from llama_cpp import Llama
import time


start_time = time.time()
try:
    llm = Llama.from_pretrained(
        repo_id="Qwen/Qwen2.5-0.5B-Instruct-GGUF",
        filename="qwen2.5-0.5b-instruct-q4_k_m.gguf",
    )
except Exception as e:
    print(f"Error loading model: {e}")
    llm = None

end_time = time.time()
print(f"Model loaded in {end_time - start_time:.2f} seconds")
