from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():

    students = [
        {"id": 1, "name": "Ajay", "course": "Python", "marks": 85},
        {"id": 2, "name": "Rahul", "course": "Flask", "marks": 90},
        {"id": 3, "name": "Amit", "course": "FastAPI", "marks": 78},
        {"id": 4, "name": "Priya", "course": "Django", "marks": 95}
    ]

    html = """
    <h1>Student Records</h1>

    <table border="1" cellpadding="10">
        <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Course</th>
            <th>Marks</th>
        </tr>

        {% for student in students %}
        <tr>
            <td>{{ student.id }}</td>
            <td>{{ student.name }}</td>
            <td>{{ student.course }}</td>
            <td>{{ student.marks }}</td>
        </tr>
        {% endfor %}
    </table>
    """

    return render_template_string(html, students=students)


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)