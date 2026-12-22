# Junta template.html + data.json e gera index.html (arquivo único)
from pathlib import Path
aqui=Path(__file__).parent   # funciona de qualquer pasta
t=(aqui/'template.html').read_text(encoding='utf-8')
d=(aqui/'data.json').read_text(encoding='utf-8')
assert t.count('__DATA__')==1, 'marcador __DATA__ ausente ou repetido no template'
# '</' vira '<\/' para um texto com </script> nos dados não encerrar o script
(aqui/'index.html').write_text(t.replace('__DATA__',d.replace('</','<\\/')),encoding='utf-8')
print('index.html gerado')
