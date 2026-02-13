def verificar_phishing(mensagem):
    # Lista de palavras suspeitas
    palavras_suspeitas = ["ganhe", "prêmio", "urgente", "desconto", "click", "promoção"]

    # Se qualquer palavra suspeita estiver na mensagem, retorna "Phishing"
    for palavra in palavras_suspeitas:
        if palavra in mensagem.lower():   # compara em minúsculas
            return "Phishing"
    
    # Se nenhuma palavra foi encontrada
    return "Seguro"


# Entrada do usuário
email_usuario = input(" ").strip()

# Resultado
resultado = verificar_phishing(email_usuario)

print("Classificação:", resultado)
