import re


def stupidBaka():
    print("You stupid baka, come and one v one me in Kansas city looser!")
    print("Press a key to continue!")
    input()

class Math:
    def __init__(self, inputTekst):
        self.inputTekst = inputTekst
        self.tall1 = None
        self.operator = None
        self.tall2 = None
        self._parse()

    def _parse(self):
        match = re.search(r"(\d+)\s*([\+\-\*/])\s*(\d+)", self.inputTekst)
        if match:
            self.tall1 = int(match.group(1))
            self.operator = match.group(2)
            self.tall2 = int(match.group(3))
        else:
            stupidBaka()

    def rekne_ut(self):
        if self.operator == "+":
            return self.tall1 + self.tall2
        elif self.operator == "-":
            return self.tall1 - self.tall2
        elif self.operator == "*":
            return self.tall1 * self.tall2
        elif self.operator == "/":
            if self.tall1 == 0 or self.tall2 == 0: return "Kan ikkje dele på null! Stupid baka"
            return self.tall1 / self.tall2
        else:
            stupidBaka()

print("Velkoment til")
print("--Omega Simple Math Computer--")
print("Skriv inn tallene du vil matte med")
print("For nå støtter kalkulatoren bare +, -, *, /")
print("Skriv inn exit/avslutt/ferdig for å avslutte")

while True:

    x = input().lower()


    if x == "exit" or x == "avslutt" or x == "ferdig":
        print("Augosjåast ein annan gong.")
        break

    oppgave = Math(x)

    if oppgave.tall1 is not None or oppgave.tall2 is not None:

        resultat = oppgave.rekne_ut()
        print(f"-> Reknar ut: {oppgave.tall1} {oppgave.operator} {oppgave.tall2}")
        print(f"-> Resultat: {resultat}")
    else:
        stupidBaka()