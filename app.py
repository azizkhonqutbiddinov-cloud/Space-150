
from flask import Flask, render_template_string

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport"
content="width=device-width, initial-scale=1">

<title>Space 150</title>

<style>
body {
    margin: 0;
    background: #070b20;
    color: white;
    font-family: Arial;
    text-align: center;
}

h1 {
    color: #00e5ff;
}

canvas {
    width: 95%;
    max-width: 400px;
    background: #10152e;
    border: 2px solid #00e5ff;
    border-radius: 12px;
    touch-action: none;
}

button {
    padding: 13px 18px;
    margin: 5px;
    border: none;
    border-radius: 10px;
    background: #00d4ff;
    font-size: 17px;
    font-weight: bold;
}

#boost {
    background: #ffd700;
}

#info {
    font-size: 18px;
    line-height: 1.6;
}
</style>
</head>

<body>

<h1>🚀 SPACE 150</h1>

<div id="info">
    Уровень: 1 / 150<br>
    Очки: 0<br>
    До следующего уровня: 5
</div>

<canvas id="game" width="400" height="600"></canvas>

<div>
    <button onclick="startGame()">Начать / заново</button>
    <button id="boost" onclick="useBoost()">⚡ Буст: 0</button>
</div>

<div>
    <button id="left">⬅️</button>
    <button id="up">⬆️</button>
    <button id="down">⬇️</button>
    <button id="right">➡️</button>
</div>

<p id="message">Уклоняйся от метеоритов!</p>

<script>
const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");

let player;
let meteors = [];
let stars = [];

let score = 0;
let level = 1;
let running = false;
let gameOver = false;
let victory = false;

let keys = {};
let spawnTimer = 0;

let boosts = [];
let activeBoost = "";
let boostTimer = 0;
let doubleTimer = 0;

const boostNames = [
    "🛡 Щит",
    "🐌 Замедление",
    "💥 Очистка",
    "⭐ Двойные очки",
    "🛡 Щит",
    "🐌 Замедление",
    "💥 Очистка",
    "⭐ Двойные очки",
    "🛡 Щит",
    "🐌 Замедление",
    "💥 Очистка",
    "⭐ Двойные очки",
    "🛡 Щит",
    "🐌 Замедление",
    "💥 Очистка"
];

function startGame() {
    player = {
        x: 180,
        y: 500,
        size: 35,
        speed: 5
    };

    meteors = [];
    score = 0;
    level = 1;

    running = true;
    gameOver = false;
    victory = false;

    boosts = [];
    activeBoost = "";
    boostTimer = 0;
    doubleTimer = 0;
    spawnTimer = 0;

    document.getElementById("message").innerText =
        "Удачи, космонавт!";

    updateInfo();
}

function updateInfo() {
    document.getElementById("info").innerHTML =
        "Уровень: " + level + " / 150<br>" +
        "Очки: " + score + "<br>" +
        "До следующего уровня: " +
        Math.max(0, level * 5 - score);

    document.getElementById("boost").innerText =
        "⚡ Буст: " + boosts.length;
}

function drawPlayer() {
    ctx.fillStyle = activeBoost === "shield"
        ? "#00ff99"
        : "#00d4ff";

    ctx.beginPath();
    ctx.moveTo(player.x + 17, player.y);
    ctx.lineTo(player.x, player.y + 35);
    ctx.lineTo(player.x + 35, player.y + 35);
    ctx.closePath();
    ctx.fill();
}

function drawMeteor(m) {
    ctx.fillStyle = "#ff4545";

    ctx.beginPath();
    ctx.arc(m.x + 17, m.y + 17, 17, 0, Math.PI * 2);
    ctx.fill();
}

function useBoost() {
    if (!running || boosts.length === 0) return;

    let boost = boosts.shift();

    if (boost === "🛡 Щит") {
        activeBoost = "shield";
        boostTimer = 5;
    }

    if (boost === "🐌 Замедление") {
        activeBoost = "slow";
        boostTimer = 6;
    }

    if (boost === "💥 Очистка") {
        meteors = [];
        document.getElementById("message").innerText =
            "💥 Все метеориты уничтожены!";
    }

    if (boost === "⭐ Двойные очки") {
        doubleTimer = 8;
        document.getElementById("message").innerText =
            "⭐ Двойные очки на 8 секунд!";
    }

    updateInfo();
}

function update() {
    if (!running) return;

    // Управление
    if (keys.left) player.x -= player.speed;
    if (keys.right) player.x += player.speed;
    if (keys.up) player.y -= player.speed;
    if (keys.down) player.y += player.speed;

    player.x = Math.max(0, Math.min(365, player.x));
    player.y = Math.max(0, Math.min(565, player.y));

    // Скорость зависит от уровня
    let meteorSpeed = 3 + level * 0.08;

    // Максимальная скорость
    meteorSpeed = Math.min(meteorSpeed, 15);

    if (activeBoost === "slow") {
        meteorSpeed *= 0.4;
    }

    // Метеориты появляются чаще
    let spawnRate = Math.max(8, 35 - level * 0.18);

    spawnTimer++;

    if (spawnTimer >= spawnRate) {
        meteors.push({
            x: Math.random() * 365,
            y: -35,
            speed: meteorSpeed * (0.7 + Math.random() * 0.5)
        });

        spawnTimer = 0;
    }

    // Движение метеоритов
    for (let i = meteors.length - 1; i >= 0; i--) {
        let m = meteors[i];

        m.y += m.speed;

        if (m.y > 600) {
            meteors.splice(i, 1);

            score += doubleTimer > 0 ? 2 : 1;

            // Новый уровень каждые 5 очков
            let newLevel = Math.min(
                150,
                Math.floor(score / 5) + 1
            );

            if (newLevel > level) {
                level = newLevel;

                document.getElementById("message").innerText =
                    "🎉 Уровень " + level + "!";
                
                // Буст каждые 10 уровней
                if (level % 10 === 0) {
                    let boostIndex = level / 10 - 1;

                    boosts.push(boostNames[boostIndex]);

                    document.getElementById("message").innerText =
                        "⚡ Буст получен: " +
                        boostNames[boostIndex];
                }

                if (level === 150) {
                    running = false;
                    victory = true;
                }
            }
        }

        // Столкновение
        let dx = player.x + 17 - (m.x + 17);
        let dy = player.y + 17 - (m.y + 17);

        if (Math.sqrt(dx * dx + dy * dy) < 30) {
            if (activeBoost !== "shield") {
                running = false;
                gameOver = true;
            }
        }
    }

    // Таймер бустов
    if (boostTimer > 0) {
        boostTimer -= 1 / 60;

        if (boostTimer <= 0) {
            activeBoost = "";
        }
    }

    if (doubleTimer > 0) {
        doubleTimer -= 1 / 60;
    }

    updateInfo();
}

function draw() {
    ctx.clearRect(0, 0, 400, 600);

    // Звёзды
    ctx.fillStyle = "white";

    for (let i = 0; i < 40; i++) {
        let x = (i * 73) % 400;
        let y = (i * 137) % 600;
        ctx.fillRect(x, y, 2, 2);
    }

    if (player) drawPlayer();

    meteors.forEach(drawMeteor);

    if (activeBoost === "shield") {
        ctx.strokeStyle = "#00ff99";
        ctx.lineWidth = 3;

        ctx.beginPath();
        ctx.arc(player.x + 17, player.y + 17, 30, 0, Math.PI * 2);
        ctx.stroke();
    }

    if (gameOver) {
        ctx.fillStyle = "white";
        ctx.font = "30px Arial";
        ctx.fillText("ИГРА ОКОНЧЕНА", 55, 270);

        ctx.font = "22px Arial";
        ctx.fillText("Уровень: " + level, 130, 315);
    }

    if (victory) {
        ctx.fillStyle = "#ffd700";
        ctx.font = "30px Arial";
        ctx.fillText("ПОБЕДА!", 125, 270);

        ctx.font = "22px Arial";
        ctx.fillText("Ты прошёл 150 уровней!", 40, 315);
    }
}

function loop() {
    update();
    draw();
    requestAnimationFrame(loop);
}

// Клавиатура
document.addEventListener("keydown", function(e) {
    if (e.key === "ArrowLeft") keys.left = true;
    if (e.key === "ArrowRight") keys.right = true;
    if (e.key === "ArrowUp") keys.up = true;
    if (e.key === "ArrowDown") keys.down = true;
});

document.addEventListener("keyup", function(e) {
    if (e.key === "ArrowLeft") keys.left = false;
    if (e.key === "ArrowRight") keys.right = false;
    if (e.key === "ArrowUp") keys.up = false;
    if (e.key === "ArrowDown") keys.down = false;
});

// Кнопки телефона
function bindButton(id, direction) {
    let button = document.getElementById(id);

    button.addEventListener("pointerdown", function(e) {
        e.preventDefault();
        keys[direction] = true;
    });

    button.addEventListener("pointerup", function() {
        keys[direction] = false;
    });

    button.addEventListener("pointerleave", function() {
        keys[direction] = false;
    });

    button.addEventListener("pointercancel", function() {
        keys[direction] = false;
    });
}

bindButton("left", "left");
bindButton("right", "right");
bindButton("up", "up");
bindButton("down", "down");

startGame();
loop();
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
