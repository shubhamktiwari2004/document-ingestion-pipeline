import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")


def encode_text(text: str) -> list[int]:
    return encoding.encode(text)


def decode_tokens(tokens: list[int]) -> str:
    return encoding.decode(tokens)


def count_tokens(text: str) -> int:
    return len(encode_text(text))
