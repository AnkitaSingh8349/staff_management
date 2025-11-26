async function getEmployee() {
    const email = document.getElementById("email").value;
    const output = document.getElementById("output");

    if (!email) {
        output.innerHTML = "Please enter an email.";
        return;
    }

    try {
        const res = await fetch("/api/employee-by-email", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ email })
        });

        const data = await res.json();

        if (!res.ok) {
            output.innerHTML = data.msg || data.error;
            return;
        }

        output.innerHTML = `
            <strong>Name:</strong> ${data.name}<br>
            <strong>Email:</strong> ${data.email}<br>
            <strong>Phone:</strong> ${data.phone || "-"}<br>
            <strong>Position:</strong> ${data.position || "-"}
        `;
    } catch (err) {
        output.innerHTML = "Something went wrong!";
        console.error(err);
    }
}
