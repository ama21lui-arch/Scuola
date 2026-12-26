# 1. Input
prodotto = input("Nome prodotto: ")
prezzo = float(input("Prezzo unitario: "))
quantita = int(input("Quantità: "))
sconto_perc = int(input("Percentuale sconto: "))
pagato = float(input("Contanti consegnati: "))

# 2. Elaborazione
subtotale = round(prezzo * quantita, 2)
importo_sconto = round(subtotale * sconto_perc / 100, 2)
totale = round(subtotale - importo_sconto, 2)
resto = round(pagato - totale, 2)

# 3. Output
linea = "=" * 30
print(linea)
print("SCONTRINO:", prodotto)
print("Subtotale:", subtotale, "euro")
print("Sconto (" + str(sconto_perc) + "%): -" + str(importo_sconto), "euro")
print("TOTALE:", totale, "euro\nResto:", resto, "euro")
print(linea)