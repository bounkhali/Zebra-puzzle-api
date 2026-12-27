from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import uvicorn
import itertools

app = FastAPI()

def solve_zebra():
    colors_list = [c for c in itertools.permutations(['red','green','white','yellow','blue']) if c.index('green')+1 == c.index('white')]
    for colors in colors_list:
        nations_list = [n for n in itertools.permutations(['Englishman','Swede','Dane','Norwegian','German'])
                        if n[0]=='Norwegian'
                        and n[colors.index('red')]=='Englishman'
                        and abs(n.index('Norwegian')-colors.index('blue'))==1]
        for nations in nations_list:
            drinks_list = [d for d in itertools.permutations(['tea','coffee','milk','beer','water'])
                           if d[2]=='milk'
                           and nations[d.index('tea')]=='Dane'
                           and d[colors.index('green')]=='coffee']
            for drinks in drinks_list:
                smokes_list = [s for s in itertools.permutations(['Pall Mall','Dunhill','Blend','Blue Master','Prince'])
                               if s[colors.index('yellow')]=='Dunhill'
                               and s[nations.index('German')]=='Prince'
                               and drinks[s.index('Blue Master')]=='beer']
                for smokes in smokes_list:
                    pets_list = [p for p in itertools.permutations(['dog','birds','cats','horse','zebra'])
                                 if p[nations.index('Swede')]=='dog'
                                 and p[smokes.index('Pall Mall')]=='birds'
                                 and abs(smokes.index('Blend')-p.index('cats'))==1
                                 and abs(p.index('horse')-smokes.index('Dunhill'))==1
                                 and abs(drinks.index('water')-smokes.index('Blend'))==1]
                    for pets in pets_list:
                        houses = []
                        for i in range(5):
                            houses.append({"house": i+1, "color": colors[i], "nation": nations[i], "drink": drinks[i], "smoke": smokes[i], "pet": pets[i]})
                        return houses
    return []

@app.get("/solve")
def solve():
    houses = solve_zebra()
    owner = [h for h in houses if h["pet"]=="zebra"][0]
    return {"houses": houses, "answer": f"{owner['nation']} owns zebra"}

@app.get("/app", response_class=HTMLResponse)
def frontend():
    return """
    <html><head><meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
    body{font-family:sans-serif;background:#0f172a;color:white;padding:15px;text-align:center}
    h1{font-size:22px} p{color:#94a3b8}
    .card{background:white;color:#111;border-radius:15px;padding:15px;margin:12px 0;text-align:left;border-left:12px solid #ccc}
    .card b{font-size:18px}
    .zebra{border:3px solid gold !important;background:#fffbe6}
    button{background:#22c55e;color:white;border:none;padding:12px 20px;border-radius:10px;font-size:16px;font-weight:bold}
    </style></head>
    <body>
    <h1>🏠 Zebra Puzzle Solver</h1>
    <p>Backend Python + FastAPI + Logic</p>
    <button onclick="load()">Solve Puzzle</button>
    <div id="result"></div>
    <script>
    async function load(){
      document.getElementById('result').innerHTML='...kan9alab...';
      let r = await fetch('/solve');
      let d = await r.json();
      let html = '<h2>'+d.answer+'</h2>';
      d.houses.forEach(h=>{
        let isZ = h.pet=='zebra' ? 'zebra' : '';
        let emoji = h.pet=='zebra' ? '🦓' : h.pet=='dog' ? '🐶' : h.pet=='cats' ? '🐱' : h.pet=='horse' ? '🐴' : '🐦';
        html += '<div class="card '+isZ+'" style="border-left-color:'+h.color+'"><b>House '+h.house+' - '+h.color+'</b><br>👤 '+h.nation+'<br>🥤 '+h.drink+'<br>🚬 '+h.smoke+'<br>'+emoji+' '+h.pet+'</div>';
      });
      document.getElementById('result').innerHTML = html;
    }
    load();
    </script></body></html>
    """

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)