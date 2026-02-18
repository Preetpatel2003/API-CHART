import random
import requests
import matplotlib.pyplot as plt


url=requests.get("https://disease.sh/v3/covid-19/countries")
response=url.json()

cases=[]
deaths=[]
recovered=[]
active=[]
country=[]
colors=[]

response.sort(key=lambda x:x["cases"],reverse=True)
for i in response[:20]:
    cases.append(i["cases"])
    deaths.append(i["deaths"])
    recovered.append(i["recovered"])
    active.append(i["active"])
    country.append(i["country"])
    colors.append(random.random())

plt.scatter(cases,deaths,s=[i/300 for i in active],alpha=0.6,c=colors)
#Enurmate---->Annonate
for i ,j in enumerate(country):
    plt.annotate(j,(cases[i],deaths[i]))
plt.show()

