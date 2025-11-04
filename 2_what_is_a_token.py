import tiktoken

encoder = tiktoken.encoding_for_model("gpt-4")

text = "OpenAI models are powerful!"

tokens = encoder.encode(text)

print("========")
print("Text:", text)
print("Tokens:", tokens)

print("========")
print("Decode text", encoder.decode(tokens))
print("========")