# 1. Input
tot_secondi = int(input("Inserisci i secondi totali: "))

# 2. Elaborazione
ore = tot_secondi // 3600
resto = tot_secondi % 3600
minuti = resto // 60
secondi = resto % 60

# 3. Output
print(ore, minuti, secondi, sep=":")