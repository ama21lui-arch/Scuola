# Mini-controllo che simula la verifica di un testo prima di inviarlo all'API di un LLM.
parole = int(input("Quante parole contiene il prompt? "))

token_stimati = parole * 1.3        # Stima approssimativa dei token in base al numero di parole

costo_stimato = token_stimati / 1000 * 0.002 # Stima approssimativa del costo (basato su $0.002 per 1000 token)

print("token stimati: ", token_stimati)
print("costo stimato: $", costo_stimato)

if token_stimati <= 4000:
    print("Prompt valido: pronto per l'invio")
else:
    sforamento = token_stimati - 4000
    print("Errore: limite superato di", sforamento, "token")