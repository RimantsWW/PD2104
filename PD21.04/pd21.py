import json
import csv


with open("uzd3.json", encoding="utf-8") as datne:
    dati = json.load(datne)
print(type(dati))


uznemumi=[]
vid_cena=[]

for vardnica in dati:
   uznemumi.append(vardnica["uznemums"])

print(vardnica)


for vardnica1 in dati:
 cena = (vardnica1["NASDAQ"]+vardnica1["NYSE"]+vardnica1["Nasdaq Riga"])/3
 vid_cena.append(cena)

print(uznemumi)
print(vid_cena)

rezultats={}

for i in range(len(uznemumi)):
    rezultats[uznemumi[i]]= vid_cena[i]

with open ("akciju_analize.csv","w",encoding="utf-8") as fails:
    WW=csv.writer(fails)


for uznemums, cena in rezultats.items():
    WW.writerow(uznemumi), WW.writerow(vid_cena)










