# Generuje zin-druk-A4.html (impozycja 2 kartek A4) z zin.html. Uruchamiac: python3 -I build_druk.py <katalog build>
import re, sys, os
b = sys.argv[1]
src = open(os.path.join(b, 'zin.html'), encoding='utf-8').read()
pages = {}
for n in range(1, 9):
    m = re.search(r'<!-- STRONA %d -->\s*(.*?)\s*<!-- /STRONA %d -->' % (n, n), src, re.S)
    if not m:
        sys.exit('brak strony %d' % n)
    pages[n] = m.group(1)
order = [(8, 1), (2, 7), (6, 3), (4, 5)]
head = src.split('<body>')[0]
head = head.replace('@page { size: 148mm 210mm; margin: 0; }', '@page { size: 297mm 210mm; margin: 0; }')
head = head.replace('<title>', '<title>DRUK A4 (impozycja): ')
script = re.search(r'<script>.*?</script>', src, re.S).group(0)
out = [head, '<body class="druk">\n']
labels = ['kartka 1, awers', 'kartka 1, rewers', 'kartka 2, awers', 'kartka 2, rewers']
for (l, r), lab in zip(order, labels):
    out.append('<!-- %s: [%d | %d] -->\n<div class="sheet">\n%s\n%s\n</div>\n' % (lab, l, r, pages[l], pages[r]))
out.append(script + '\n</body>\n</html>\n')
open(os.path.join(b, 'zin-druk-A4.html'), 'w', encoding='utf-8').write(''.join(out))
print('ok', [o for o in order])
