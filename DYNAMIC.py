import requests
import matplotlib.pyplot as plt

# User input
userin = input("Enter Country Name (e.g. USD/INR): ")

# API call
url = f"https://api.exchangerate-api.com/v4/latest/{userin}"
response = requests.get(url).json()

country = []
price = []

# Get first 10 exchange rates
for i, j in list(response["rates"].items())[:10]:
    country.append(i)
    price.append(j)

print(country)
print(price)

# Plot graph
plt.plot(country, price, marker="o")
plt.xlabel("Country")
plt.ylabel("Price")
plt.title(f"Exchange Data of {userin}")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
