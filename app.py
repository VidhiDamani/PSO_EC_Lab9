from flask import Flask, render_template, request, jsonify
import random
import re

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/run", methods=["POST"])
def run():
    try:
        data = request.json

        dim = int(data["dim"])
        func_str = data["func"]
        lb = float(data["lb"])
        ub = float(data["ub"])

        # Fix input like 5x1 → 5*x1
        func_str = re.sub(r'(\d)(x\d+)', r'\1*\2', func_str)

        def fitness(x):
            variables = {f"x{i+1}": x[i] for i in range(dim)}
            try:
                return eval(func_str, {}, variables)
            except:
                raise ValueError("Invalid function. Use x1, x2 format.")

        num_particles = 10
        iterations = 30

        particles = [[random.uniform(lb, ub) for _ in range(dim)] for _ in range(num_particles)]
        velocities = [[0]*dim for _ in range(num_particles)]

        pbest = particles[:]
        gbest = min(particles, key=fitness)

        history = []

        for _ in range(iterations):
            step = []

            for i in range(num_particles):
                for d in range(dim):
                    r1, r2 = random.random(), random.random()

                    velocities[i][d] = (
                        0.5 * velocities[i][d]
                        + r1 * (pbest[i][d] - particles[i][d])
                        + 2 * r2 * (gbest[d] - particles[i][d])
                    )

                    particles[i][d] += velocities[i][d]

                    # Apply bounds
                    particles[i][d] = max(lb, min(particles[i][d], ub))

                if fitness(particles[i]) < fitness(pbest[i]):
                    pbest[i] = particles[i]

                step.append(particles[i][:])

            gbest = min(pbest, key=fitness)
            history.append(step)

        return jsonify({
            "best": gbest,
            "value": fitness(gbest),
            "history": history,
            "lb": lb,
            "ub": ub
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(debug=True)