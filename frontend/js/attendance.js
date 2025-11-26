document.addEventListener("DOMContentLoaded", () => {
    const token = localStorage.getItem("token");
    const table = document.getElementById("attendanceTable");
    const checkInBtn = document.getElementById("checkInBtn");
    const checkOutBtn = document.getElementById("checkOutBtn");

    if (!token) {
        window.location.href = "/login";
        return;
    }

    async function loadAttendance() {
        const res = await fetch("/api/attendance", {
            headers: { "Authorization": "Bearer " + token }
        });
        if (!res.ok) return alert("Failed to load attendance");

        const data = await res.json();
        const tbody = table.querySelector("tbody");
        tbody.innerHTML = "";

        data.forEach(row => {
            const tr = tbody.insertRow();
            tr.innerHTML = `
                <td>${row.id}</td>
                <td>${row.check_in}</td>
                <td>${row.check_out || ""}</td>
            `;
        });
    }

    checkInBtn.onclick = async () => {
        const res = await fetch("/api/attendance/checkin", {
            method: "POST",
            headers: { "Authorization": "Bearer " + token }
        });
        const data = await res.json();
        alert(data.msg || data.error);
        loadAttendance();
    };

    checkOutBtn.onclick = async () => {
        // Checkout last attendance record that is not checked out
        const resList = await fetch("/api/attendance", {
            headers: { "Authorization": "Bearer " + token }
        });
        const list = await resList.json();
        const last = list.find(l => l.check_out === null);
        if (!last) return alert("No active check-in found!");

        const res = await fetch(`/api/attendance/checkout/${last.id}`, {
            method: "PUT",
            headers: { "Authorization": "Bearer " + token }
        });
        const data = await res.json();
        alert(data.msg || data.error);
        loadAttendance();
    };

    loadAttendance();
});
