text = "RIJ AZKKZHC PIKCE XT ACKCUXJHX SZX, E NZ PEJXKE, PXGIK XFDKXNEQE RIPI RIPQEHCK ET OENRCNPI AXNAX ZJ RKCHXKCI AX CJAXDXJAXJRCE AX RTENX, E ACOXKXJRCE AXT RITEQIKERCIJCNPI OKXJHXDIDZTCNHE AX TE ACKXRRCIJ EJEKSZCNHE. AZKKZHC OZX ZJ OERHIK AX DKCPXK IKAXJ XJ XT DEDXT AX TE RTENX IQKXKE XJ REHETZJVE XJ GZTCI AX 1936. DXKI AZKKZHC, RIPI IRZKKX RIJ TEN DXKNIJETCAEAXN XJ TE MCNHIKCE, JI REVI AXT RCXTI. DXKNIJCOCREQE TE HKEACRCIJ KXvITZRCIJEKCE AX TE RTENX IQKXKE. NZ XJIKPX DIDZTEKCAEA XJHKX TE RTENX HKEQEGEAIKE, KXOTXGEAE XJ XT XJHCXKKI PZTHCHZACJEKCI XJ QEKRXTIJE XT 22 AX JIvCXPQKX AX 1936, PZXNHKE XNE CAXJHCOCRERCIJ. NZ PZXKHX OZX NCJ AZAE ZJ UITDX IQGXHCvI ET DKIRXNI KXvITZRCIJEKCI XJ PEKRME. NCJ AZKKZHC SZXAI PEN TCQKX XT REPCJI DEKE SZX XT XNHETCJCNPI, RIJ TE RIPDTCRCAEA AXT UIQCXKJI AXT OKXJHX DIDZTEK V AX TE ACKXRRCIJ EJEKSZCNHE, HXKPCJEKE XJ PEVI AX 1937 TE HEKXE AX TCSZCAEK TE KXvITZRCIJ, AXNPIKETCLEJAI E TE RTENX IQKXKE V OERCTCHEJAI RIJ XTTI XT DINHXKCIK HKCZJOI OKEJSZCNHE."

letrak = {}

for j in text:
   if j.isalpha():
      if j in letrak:
         letrak[j] = letrak[j] + 1
      else:
         letrak[j] = 1

ordenatuta = dict(sorted(letrak.items(), key=lambda x: x[1], reverse=True))
print(ordenatuta)
letras = [
    "e", "a", "o", "l", "s", "n", "d",
    "r", "u", "i", "t", "c", "p", "m",
    "y", "q", "b", "h", "g", "f", "v",
    "j", "ñ", "z", "x", "k", "w"
]

repl = {'X': 'e', 'E': 'a', 'K': 'r', 'I': 'o', 'C': 'i', 'J': 'n', 'T': 'l', 'A': 'd', 'R': 'c', 'Z': 'u', 'H': 't', 'N': 's', 'P': 'm', 'D': 'p', 'Q': 'b', 'O': 'f', 'S': 'q', 'G': 'j', 'V': 'y', 'v': 'v', 'U': 'g', 'M': 'h', 'F': 'x', 'L': 'z'}

print(repl)
print(text)
def deszifratu(testua):
   nuevo = testua
   for p in repl.keys():
      nuevo = nuevo.replace(p, repl[p])
   return nuevo
print(deszifratu(text))