from random import *
ostud=["piim", "sai", "leib", "õunad", "juust"]
hinnad=[]
for i in range(len(ostud)):
    hind=round(uniform(0.5, 3), 2)
    hinnad.append(hind)
print("Tere tulemast ostunimekirja programmi!")
print("Meil on: ", ostud)
print("Hinnad on: ", hinnad)
for i in range(len(ostud)):
    print(f"kui palju {ost} soovid osta? ")


vastus=input(f"Kui palju {ost} soovid osta? ")

if vastus.lower()=="jah":
     while True:
         kogus=input(f"Kui palju {ost} soovid osta? ")
         if kogus.isdigit():
             kogus=int(kogus)
             summa=kogus*hinnad[ostud.index(ost)]
             ostukorv.append((ost, kogus, hinnad[ostud.index(ost)], summa))
             break
         else:
             print("Vale sisend! Palun siseta täisarv.")

vastus=input(f"Kaas soovid osta {ost} soovid osta? ")
if kogus.isdigit():
    kogus=int(kogus)
    summa=kogus*hinnad[ostud.index(ost)]
    ostukorv.append((ost, kogus, hinnad[ostud.index(ost)], summa))
    break
else:
    print("Vale sisend! Palun sisesta täisarv.") #mõelge mis toimub kui vastus on "ei" või midagi muud, siis jätkame järgmise tootega
elif vastus.lower()=="ei":
    continue
else:
    print("Vale sisend! Palun sisesta 'jah' või 'ei' .")

kokku=0
for ost in ostukorv:
    kokku+=ost[3]
print("Tšekk:")
for ost in ostukorv:
    print(f"{ost[0]} - {ost[1]} tk - {ost[2]} € - {ost[3]} €")
print(f"Kokku: {kokku} €")
#Lisa lõppu kott, algusesse munad, eemalda leib. sorteeri tähestiku järgi ja väljasta iga toode eraldi real numbriga.
ostud.append("kott")
ostud.insert(0, "munad")
ostud.remove("leib")
ostud.sort()
for i, toode in enumerate(ostud, 1): # 1-sta numbrist alustamine
    print(f"{i}. {toode}")
    #2. hinded
    #Antud on hinnete list.
    #Väljast hinnete arv,m keskmine (kaks komakohta), parim ja halvim hinne ning mitu viit on.
    hinded=[3,5,4,2,5,1,4,3,2]
    print("Hinnete arv:", len(hinded))
    print("Keskmine hinne:", round(sum(hinded)) / len(hinded),2)
    print("Parim hinne:", max(hinded))
    print("Halvim hinne:", min(hinded))
    print("Viite on:", hindd.count(5))
    # 3.
    # Salvesta nädalapäevade nimed listi. Küsi number 1–7 ja väljasta vastav päev ilma if…elif-ahelata, kasutades indeksit. Kontrolli,
    # et number oleks õiges vahemikus.
    nädalapäevad=["Esmaspäev", "Teisipäev", "Kolmapäev", "Neljapäev", "Reede","Laupäev",
                  "Pühapäev"]
    while True:
        päev = input("Sisesta nädalapäeva number (1-7): ")
        if päev.isdigit():
            päev = int(päev)
            if 1 <= päev <= 7:
                print("Nädalapäev:", nädalapäevad[päev - 1])
                break
            else:
                print("Vale number! Palun sisesta number vahemikus 1-7.")
        else:
            print("Vale sisend! Palun sisesta number.")
#4. Viis arvu
# Küsi kasutajalt 5 arvu ja salvesta need listi. 
# Väljasta list sisestamise järjekorras, tagurpidi ja kasvavalt sorteerituna.
arvud=[]
for i in range(5):
    while True:
        arv = input(f"Sisesta {i+1}: ")
        try:
            arv = float(arv)
            arvud.append(arv)
            break
        except ValueError:
            print("Vale sisend! Palun sisesta arv.")
print("Sisestatud arvud:",)
print("Tagurpidi:", arvud[::-1]) #arvud.reverse()
print("Kasvavalt:", sorted(arvud))
print("kahanevalt:", sorted(arvud, reverse=True))
#5. Paaris ja paaritu
# Loo 10 juhusliku arvuga list (1–100).
# Jaga arvud kahte uude listi: paarisarvud ja paaritud arvud.
# Väljasta mõlemad listid ja nende pikkused.
arvud=[]
paarus=[]
paaritu=[]

#arvud=[randint(1, 100)]