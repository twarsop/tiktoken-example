import tiktoken

if __name__ == "__main__":
    # Pick an encoding, "o200k_base" is used by recent (12/2026) OpenAI models
    enc = tiktoken.get_encoding("o200k_base")
    
    text = input("Enter some text: ")
    
    # Text -> list of integer token IDs
    tokens = enc.encode(text)
    print(f"Token IDs: {tokens}")
    print(f"Token count: {len(tokens)}")

    # See which piece of text each token represents
    for t in tokens:
        piece = enc.decode_single_token_bytes(t).decode("utf-8", errors="replace")
        print(f"{t:>8} -> {piece!r}")

    # Token IDs -> text (round-trips back to the original)
    print(f"Decoded: {enc.decode(tokens)}")
