import sys

c = open('build_matriz.py', encoding='utf-8').read()
js = open('test.js', encoding='utf-8').read()

js_start = js.find('const originalData')
js_end = js.rfind('</script>')
js_code = js[js_start:js_end]

# In build_matriz.py
b_start = c.find('<script', c.find('<!-- Matrix -->'))
b_end = c.rfind('</script>') + len('</script>')

new_script = '<script>\n        ' + js_code + '\n    </script>'

c = c[:b_start] + new_script + c[b_end:]
open('build_matriz.py', 'w', encoding='utf-8').write(c)
print('Restored successfully')
