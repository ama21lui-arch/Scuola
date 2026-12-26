# 1. Input
ora_partenza = int(input("Ora di partenza (0-23): "))
min_partenza = int(input("Minuti di partenza (0-59): "))
durata = int(input("Durata del viaggio in minuti: "))

# 2. Elaborazione
minuti_totali = ora_partenza * 60 + min_partenza + durata
ore_totali = minuti_totali // 60
minuti_arrivo = minuti_totali % 60

ora_arrivo = ore_totali % 24
giorni_dopo = ore_totali // 24

# 3. Output
print("Arrivo previsto:", end=" ")
print(ora_arrivo, minuti_arrivo, sep=":")
print("Giorni dopo:", giorni_dopo)