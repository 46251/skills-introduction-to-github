def render_chat(messages: list[dict], add_generation_prompt: bool = False) -> str:
    """Render messages as <|role|>\ncontent<|end|>\n, optionally ending with an open assistant header."""
    output = ""
    for x in messages:
        output += f'<|{x["role"]}|>\n{x["content"]}<|end|>\n'
    if add_generation_prompt == True:
        output += "<|assistant|>\n"
    return output


def split_on_specials(text: str, specials: list[str]) -> list[str]:
    """Split text so each special token is its own piece (longest match first); other text is kept as pieces."""
    i = 0
    start = 0
    lst = []
    
    while i < len(text):
        matches = []
        found = False
        for special in specials:
            if text.startswith(special, i):
                found = True
                matches.append(special)
        if not found:
            i += 1
        else:
            if start < i:
                lst.append(text[start:i])
            lst.append(max(matches, key=len))
            i += len(max(matches, key=len))
            start = i
            
    if start != i:
        lst.append(text[start:i])

    return lst
