# A list of AI models
models = ["GPT-4", "Claude 3", "Llama 3", "Gemini"]

# A dictionary storing their parameter sizes (in billions)
model_sizes = {
    "GPT-4": 1800,
    "Claude 3": 200,
    "Llama 3": 8,
    "Gemini": 1000
}

# A loop to print the data
for model in models:
    size = model_sizes[model]
    print(f"The {model} model has roughly {size} billion parameters.")