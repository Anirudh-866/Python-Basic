
#String are immutable
a="Anirudh"
print(a.upper())
print(a.lower())
print(len(a))
b="kumar!!!!!"
b="!!!!!kumar!!!!!!!!"
print(b.rstrip("!"))
print(b.replace("kumar","shree"))
print(b.split(" "))

heading="welcome to goa shingham"
print(heading.capitalize())

print(heading.center(50))
print(a.count("Anirudh"))
print(b.endswith("!"))
print(heading.find("to"))
print(heading.isalnum())
print(heading.isalpha())
print(heading.isprintable())
print(heading.isspace())
print(heading.istitle())
print(heading.startswith("welcome"))
print(heading.swapcase())