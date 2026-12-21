# 1. Fattura con IVA (imponibile 750, IVA 22%)
print(1200 * 22 / 100)           # importo IVA (264.0)
print(1200 + 750 * 22 / 100)     # totale fattura (1365.0)

# 2. Sconto (prezzo 85, sconto 15%)
print(85 * 15 / 100)            # importo dello sconto (12.75)
print(85 - 85 * 15 / 100)       # prezzo finale (72.25)

# 3. Budget mensile (entrate 1005, spese fisse 400)
print(1005 - 400)               # quanto resta (605)
print(400 / 1005 * 100)         # percentuale delle spese fisse (~39.8%)
