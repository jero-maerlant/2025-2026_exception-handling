# *****************************
# * TOETS: EXCEPTION HANDLING *
# *****************************

# Naam  = 
# Klas  = 
# Datum = 

# ***************
# * Introductie *
# ***************
# In deze toets oefen je met het afhandelen van fouten (exceptions) in Python programma's.
# Je krijgt meerdere korte programma's waarin de invoer of berekening een fout kan veroorzaken.
 
# Doel van deze toets
# - Identificeren van mogelijke fouten die een programma kunnen laten stoppen.
# - Code verplaatsen zodat fouten correct worden afgehandeld.
# - Try-except blokken toevoegen om runtime-fouten op te vangen.
# - Foutmeldingen op een duidelijke en veilige manier tonen aan de gebruiker.

# Waarom is dit belangrijk?
# In echte programma's kunnen fouten overal optreden: verkeerde invoer van gebruikers,
# ontbrekende modules of onverwachte berekeningen. Programma's die fouten niet correct
# afhandelen, stoppen abrupt of veroorzaken verwarring bij de gebruiker. 
# Door exception handling toe te passen
# - blijft je programma stabiel, ook bij onverwachte invoer,
# - kun je gebruikers duidelijke instructies geven,
# - voorkom je dat het programma crasht en
# - maak je je code robuust en professioneel.

# Werk zorgvuldig en test je aanpassingen voor je het programma indient via GitHub Classroom, als 'toets_exception_handling.py'

# ***************
# * PROGRAMMA 1 *
# ***************
# Dit programma berekent de schuine zijde c voor 2 opgegeven rechthoekszijden a en b (stelling van Pythagoras)

# _Opgave 1_
# Wanneer de gebruiker voor a de waarde 9 opgeeft maar b leeg laat (Enter zonder waarde), treedt er een fout op en ontstaat uiteindelijk een NameError.
# 1.a Verplaats 1 regel code zodat de NameError niet meer kan voorkomen.
# 1.b Verklaar waarom die regel verplaatst moet worden.
try:
    a,b = "",""
    print("Berekenen van de schuine zijde c voor de rechthoekszijden a en b (v1)")
    a=float(input("Geef de rechthoekzijde a op (cm) "))
    b=float(input("Geef de rechthoekzijde b op (cm) "))
    c=(a**2 + b**2)**(1/2)
except ValueError:
    print("Geef geldige numerieke waarden op voor a en b")
else:
    pass # The pass statement is used as a placeholder for future code. It does nothing but avoids getting an error.
finally:
    print("De schuine zijde bedraagt", round(c,2), "cm")
    print("Einde van het programma")

# _Opgave 2_
# We ontvangen een tweede versie van onze programmeur maar stellen vast dat met die oplossing nog een exception (of exception groep) niet opgevangen wordt.
# 2.a Welke exception(s) worden in deze versie nog niet opgevangen en kunnen bij bepaalde invoer tot een runtime-fout leiden?
# 2.b Pas het programma aan zodat deze exception(s) niet meer kunnen optreden.
try:
    a,b = "",""
    print("Berekenen van de schuine zijde c voor de rechthoekszijden a en b (v2)")
    a=float(input("Geef de rechthoekzijde a op (cm) "))
    b=float(input("Geef de rechthoekzijde b op (cm) "))
except ValueError:
    print("Geef geldige numerieke waarden op voor a en b")
else:
    pass # The pass statement is used as a placeholder for future code. It does nothing but avoids getting an error.
finally:
    c=(a**2 + b**2)**(1/2)
    print("De schuine zijde bedraagt",round(c,2), "cm")
    print("Einde van het programma")

# ***************
# * PROGRAMMA 2 *
# ***************
# Dit programma berekent het volume van een kegel
# De straal en hoogte worden opgevraagd aan de gebruiker (in cm)
# Het volume van de kegel wordt berekend volgens de formule V = (1/3) * pi * r^2 * h
# V = 485.97 cm³ voor straal = 7.5 en hoogte = 8.25

# _Opgave 3_
# Bestudeer onderstaand programma en 
# 3.a Voeg extra foutafhandeling toe zodat alle relevante exceptions die tijdens de berekening van het volume kunnen optreden worden opgevangen.
# 3.b Omdat deze foutafhandeling generiek is, kennen we het type fout niet op voorhand. Toon daarom de opgetreden exception aan de gebruiker.
try:
    from math import pi, pow
except ImportError:
    print("Het programma was niet in staat om 'pi' of 'pow' in te laden!")
else:
    straal = float(input("Geef de straal op (in cm) "))
    hoogte = float(input("Geef de hoogte op (in cm) "))
    volume_van_kegel = pi * pow(straal,2) * hoogte / 3
    print(f"Het volume van de kegel bedraagt {volume_van_kegel:.2f} cm³")