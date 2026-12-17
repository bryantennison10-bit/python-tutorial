#pypi.org
from faker import Faker

fake = Faker()

name =fake.name()
print(name)

cityname = fake.city()
print(cityname)

countryname = fake.country()
print(countryname)

address = fake.address()
print(address)