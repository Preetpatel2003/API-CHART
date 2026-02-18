import requests
import matplotlib.pyplot as plt
url=requests.get("https://countriesnow.space/api/v0.1/countries/population")
response=url.json()

name=[]
population=[]

for i in response["data"][:10]:
    name.append(i["country"])
    population.append(i["populationCounts"][-1]["value"])


plt.figure(figsize=(12,6))
plt.bar(name,population,color="chocolate")
plt.xlabel("Country")
plt.ylabel("Population")
plt.title("COUNTRY WISE POPULATION")
plt.xticks(fontsize=8,rotation=45,ha="right")
plt.tight_layout()
plt.show()
#
