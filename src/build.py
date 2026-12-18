# Genera index.html: python3 src/build.py
# Con .trabajo/ presente, antes rehace src/data.json desde las preguntas de los agentes (sin las citas del tema).
import json, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
src, work = root / 'src', root / '.trabajo'
TEMAS = ['Lenguaje como acto de construcción de la realidad', 'Axiomas de la comunicación humana',
         'Habilidades comunes y transversales a la entrevista', 'Perspectivas teóricas sobre la entrevista en psicoterapia',
         'La devolución de la entrevista', 'Relación entre entrevistador y entrevistado', 'Habilidades del proceso terapéutico']
if (work / 'preguntas1.json').exists():
    data = [{'t': t, 'qs': [{k: q[k] for k in 'qoax'} for q in json.loads((work / f'preguntas{n}.json').read_text())]}
            for n, t in enumerate(TEMAS, 1)]
    (src / 'data.json').write_text(json.dumps(data, ensure_ascii=False, indent=1))
data = json.loads((src / 'data.json').read_text())
html = (src / 'template.html').read_text().replace('__DATA__', json.dumps(data, ensure_ascii=False, separators=(',', ':')))
html = html.replace('<style>\n', '<style>\n[hidden]{display:none!important}\nbody{margin:0}\n', 1)
head, body = html.split('<main>', 1)
(root / 'index.html').write_text('<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
    + head + '</head>\n<body>\n<main>' + body + '</body>\n</html>\n')
print('ok', sum(len(e['qs']) for e in data), 'preguntas')
