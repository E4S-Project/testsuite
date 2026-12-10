from vllm import LLM, SamplingParams

def main():
    prompt = ["What is the capital of Oregon?"]
    sampling_params = SamplingParams(temperature=0.8, top_p=0.95, max_tokens=7)

    llm = LLM(model="Qwen/Qwen2.5-1.5B-Instruct", gpu_memory_utilization=0.2)
    output = llm.generate(prompt, sampling_params)

    print(f"Prompt: {output[0].prompt!r}, Generated text: {output[0].outputs[0].text!r}")

if __name__=="__main__":
    main()

