import http.server
import socketserver
import webbrowser
import os

# 1. Генерируем HTML с новогодней анимацией
HTML = """<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<title>🎄 С Новым Годом! 🎄</title>
<style>
  body {
    margin: 0;
    overflow: hidden;
    background: linear-gradient(180deg, #0a1a3a 0%, #1a3a6a 100%);
    font-family: 'Comic Sans MS', cursive;
  }
  canvas { display: block; position: absolute; top: 0; left: 0; }
  .greeting {
    position: absolute;
    top: 50%; left: 50%;
    transform: translate(-50%, -50%);
    color: #fff;
    text-align: center;
    text-shadow: 0 0 20px #ff0, 0 0 40px #f0f;
    z-index: 10;
    animation: glow 2s ease-in-out infinite alternate;
  }
  .greeting h1 { font-size: 64px; margin: 0; }
  .greeting p  { font-size: 28px; }
  @keyframes glow {
    from { text-shadow: 0 0 10px #ff0, 0 0 20px #f0f; }
    to   { text-shadow: 0 0 30px #ff0, 0 0 60px #f0f, 0 0 80px #0ff; }
  }
</style>
</head>
<body>
  <canvas id="snow"></canvas>
  <div class="greeting">
    <h1>🎄 С Новым 2027 Годом! 🎄</h1>
    <p>Пусть сбудутся все мечты ✨</p>
  </div>
<script>
  const canvas = document.getElementById('snow');
  const ctx = canvas.getContext('2d');
  canvas.width = innerWidth;
  canvas.height = innerHeight;
  const flakes = Array.from({length: 150}, () => ({
    x: Math.random()*canvas.width,
    y: Math.random()*canvas.height,
    r: Math.random()*4 + 1,
    s: Math.random()*2 + 0.5,
    d: Math.random()*0.5
  }));
  function draw() {
    ctx.clearRect(0,0,canvas.width,canvas.height);
    ctx.fillStyle = 'rgba(255,255,255,0.9)';
    for (let f of flakes) {
      ctx.beginPath();
      ctx.arc(f.x, f.y, f.r, 0, Math.PI*2);
      ctx.fill();
      f.y += f.s;
      f.x += Math.sin(f.d) * 0.5;
      if (f.y > canvas.height) { f.y = -5; f.x = Math.random()*canvas.width; }
    }
    requestAnimationFrame(draw);
  }
  draw();
  addEventListener('resize', () => { canvas.width = innerWidth; canvas.height = innerHeight; });
</script>
</body>
</html>"""

# 2. Сохраняем файл
filename = "newyear.html"
with open(filename, "2", encoding="utf-8") as f:
    f.write(HTML)

# 3. Запускаем локальный сервер
PORT = 8000
os.chdir(os.path.dirname(os.path.abspath(__file__)) or ".")

print(f"🎄 Сервер запущен!")
print(f"🔗 Открой в браузере: http://localhost:{PORT}/{filename}")
print(f"   Нажми Ctrl+C, чтобы остановить.\n")

webbrowser.open(f"http://localhost:{PORT}/{filename}")

with socketserver.TCPServer(("", PORT), http.server.SimpleHTTPRequestHandler) as httpd:
    httpd.serve_forever()