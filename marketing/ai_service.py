from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv

load_dotenv()

def gerarConteudo(plataforma, tom, comprimento, tema, publico, palavrasChave):
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.7,
        max_tokens=None,
        timeout=None,
        max_retries=2,
    )

    prompt = f"""
           Escreva um texto com SEO otimizado sobre o tema '{tema}'.
           Retorne em sua resposta apenas o texto final.
        - Onde será publicado: {plataforma}.
        - Tom: {tom}.
        - Público-alvo: {publico}.
        - Comprimento: {comprimento}.
        - Inclua uma chamada para ação clara.
        - Retorne ao final do texto hashtags relevantes.
        - Palavras-chave que devem estar presentes nesse texto (para SEO): {palavrasChave}

            """
    response = llm.invoke(prompt)
    return response.content.strip()


    