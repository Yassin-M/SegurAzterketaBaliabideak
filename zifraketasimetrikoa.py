text = "TS QFQSOLOL RT YKTEXTFEOQL HTKDOZT KGDHTK XF EOYKQRG LXLZOZXEOGF. TFEGFZKQK SQ TLZKXEZXKQ HGRKQL KTEGFLZKXOK. ZLXOXKL XTG QSZ GLXGZFKG ZKQ KTEGFLZKXOK HTK QXTIQF. LO KUSAK TFKRZKQK TFEGZKQK TS DTFLQPT GKOUOFQS."

letrak = {}

for j in text:
   if j.isalpha():
      letrak[j] = letrak[j] + 1
      

ordenatuta = dict(sorted(letrak.items(), key=lambda x: x[1], reverse=True))
print(ordenatuta)
letras = [
    "e", "a", "o", "l", "s", "n", "d",
    "r", "u", "i", "t", "c", "p", "m",
    "y", "q", "b", "h", "g", "f", "v",
    "j", "ñ", "z", "x", "k", "w"
]

repl = {'K': 'e', 'T': 'a', 'C': 'x', 'Y': 'o', 'I': 'd', 'Q': 'i', 'S': 'l', 'B': 'r', 'W': 'n', 'U': 'g', 'D': 't', 'F': 'u', 'V': 'm', 'Z': 'p', 'G': 'v', 'P': 'b', 'A': 'q', 'L': 'y', 'Ñ': 'h', 'M': 'z', 'U': 'c', 'E': 'j', 'X': 's', 'N': 'w'}

print(repl)
print(text)
def deszifratu(testua):
   nuevo = testua
   for p in repl.keys():
      nuevo = nuevo.replace(p, repl[p])
   return nuevo
print(deszifratu(text))