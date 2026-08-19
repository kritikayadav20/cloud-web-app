from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

tasks = []

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Student Task Manager</title>
</head>
<body>

    <h1>Student Task Manager</h1>

    <form method="POST" action="/add">
        <input type="text" name="task" placeholder="Enter a task" required>
        <button type="submit">Add Task</button>
    </form>

    <h3>
        Total: {{ tasks|length }}
        |
        Completed: {{ completed }}
        |
        Pending: {{ pending }}
    </h3>

    {% if tasks %}
        <ul>
        {% for task in tasks %}
            <li>
                {% if task.completed %}
                    <s>{{ task.text }}</s>
                {% else %}
                    {{ task.text }}
                {% endif %}

                {% if not task.completed %}
                    <a href="/complete/{{ loop.index0 }}">Complete</a>
                {% endif %}

                <a href="/delete/{{ loop.index0 }}">Delete</a>
            </li>
        {% endfor %}
        </ul>
    {% else %}
        <p>No tasks added yet.</p>
    {% endif %}

</body>
</html>
"""


@app.route("/")
def home():
    completed = sum(task["completed"] for task in tasks)
    pending = len(tasks) - completed

    return render_template_string(
        HTML,
        tasks=tasks,
        completed=completed,
        pending=pending
    )


@app.route("/add", methods=["POST"])
def add_task():
    task = request.form["task"].strip()

    if task:
        tasks.append({
            "text": task,
            "completed": False
        })

    return redirect("/")


@app.route("/complete/<int:index>")
def complete_task(index):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True

    return redirect("/")


@app.route("/delete/<int:index>")
def delete_task(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)

    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)