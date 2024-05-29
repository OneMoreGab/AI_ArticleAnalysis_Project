from transformers import pipeline
from transformers import GenerationConfig, GPT2Tokenizer

tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
config = GenerationConfig(max_new_tokens=300, temperature=0.5, num_return_sequences=1)

# Define the product features and attributes
features = ["lightweight", "durable", "waterproof"]
category = "backpack"
brand = "Acme"

# Generate a product description using GPT-2
generator = pipeline('text-generation', model='gpt2', generation_config = config)
prompt = f"Write a product description for a {category} that is {', '.join(features)} and made by {brand}.\n\n"

# Experiment with changing the arguments in this function
description = generator(prompt,
                        do_sample = True,
                        temperature = 0.7,
                        max_new_tokens = 500,
                        no_repeat_ngram_size=2,
                        pad_token_id = tokenizer.eos_token_id)[0]['generated_text'].strip()

# Print the generated description
print(description)