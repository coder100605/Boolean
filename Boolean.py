## 1. verifica se un numero è positivo

x = 10
risultato = x > 0
print(risultato)

## 2. verifica se due stringhe sono uguali

s1 = "ciao mondo"
s2 = "ciao mondo"
print(s1==s2)

## 3. verifica che due numeri siano positivi

a = 5
b = 10
risultato = a > 0 and b > 0
print(risultato)

## 4. chiedi età e patente, se età > 18 e patente sì, può guidare (True), altrimenti no (False)

eta = int(input("inserisci la tua età: "))
patente =input("Hai la patente? ")
risultato = eta > 18 and patente == "sì"
print(risultato)
if risultato == True:
    print("Complimenti! Puoi guidare!")
else:
    print("Mi dispiace ma non puoi ancora guidare!")

## 5. può entrare in biblioteca solo chi non è in ritardo per la resituzione dei libri 
# o chi ha un abbonamento premium

ritardo = input("Sei in ritardo per la restituzione? ")
premium = input("Hai l'abbonamento premium? ")
ingresso = ritardo == "no" or premium == "sì"
print(ingresso)
if ingresso == True:
    print("Complimenti! Puoi entrare!")
else:
    print("Ritenta! Sarai più fortunato!")