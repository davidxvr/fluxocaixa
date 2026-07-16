import re
c = open('build_matriz.py', encoding='utf-8').read()

c = c.replace('''    <script>
        try {
        const originalData = {json.dumps(data_json)};
        
        // Populate Month options
        let monthsSet = new Set();
        originalData.forEach(r => {
            const [y, m] = r.Data.split('-');
            monthsSet.add(`${y}-${m}`);
        });''', '''    <script>
        try {{
        const originalData = {json.dumps(data_json)};
        
        // Populate Month options
        let monthsSet = new Set();
        originalData.forEach(r => {{
            const [y, m] = r.Data.split('-');
            monthsSet.add(`${{y}}-${{m}}`);
        }});''')

c = c.replace('''        updateMes(); // This initializes days and calls renderMatrix()
        } catch (e) {
            document.body.innerHTML = "<h1 style='color:red; margin: 20px; font-size: 20px;'>JS ERROR: " + e.message + "</h1><pre style='color:red; margin: 20px; font-size: 14px;'>" + e.stack + "</pre>";
        }
    </script>''', '''        updateMes(); // This initializes days and calls renderMatrix()
        }} catch (e) {{
            document.body.innerHTML = "<h1 style='color:red; margin: 20px; font-size: 20px;'>JS ERROR: " + e.message + "</h1><pre style='color:red; margin: 20px; font-size: 14px;'>" + e.stack + "</pre>";
        }}
    </script>''')

open('build_matriz.py', 'w', encoding='utf-8').write(c)
