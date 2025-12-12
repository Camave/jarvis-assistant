import ollama


def cerveau(text,MODELE="llama3.2"):
    reponse = ollama.chat(model= MODELE, messages=text, options={
            "num_ctx": 2048, # Moins de mémoire contextuelle
        })
    return reponse