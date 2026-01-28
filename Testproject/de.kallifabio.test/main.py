import geocoder

g = geocoder.ip('192.168.178.45')
var = g.address


def print_hi(vorname, nachname, age):
    print(f'Hi, {vorname} {nachname}')
    print(f'Dein Alter: {age}' + g.address)


if __name__ == '__main__':
    print_hi('Pascal', 'Nitschke', '19' + g.address)
