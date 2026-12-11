const form = document.getElementById("studentForm");
const studentList = document.getElementById("studentList");

// Display students
async function loadStudents() {
    const response = await fetch("/students");
    const students = await response.json();

    studentList.innerHTML = "";

    students.forEach(student => {
        const row = document.createElement("tr");

        [student.id, student.name, student.email,
         student.course, student.phone].forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value;
            row.appendChild(cell);
        });

        studentList.appendChild(row);
    });
}

// Add student
form.addEventListener("submit", async function(event) {
    event.preventDefault();

    const student = {
        name: document.getElementById("name").value,
        email: document.getElementById("email").value,
        course: document.getElementById("course").value,
        phone: document.getElementById("phone").value
    };

    const response = await fetch("/students", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(student)
    });

    if (response.ok) {
        alert("Student Added Successfully!");
        form.reset();
        loadStudents();
    } else {
        alert("Unable to add student.");
    }
});

// Load students when page opens
loadStudents();