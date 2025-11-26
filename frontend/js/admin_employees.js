document.addEventListener('DOMContentLoaded', () => {
    const token = localStorage.getItem('token');
    const table = document.getElementById('employeeTable').querySelector('tbody');
    const addBtn = document.getElementById('addBtn');

    const API_PREFIX = '/api'; // Use this for all backend calls

    if (!token) {
        window.location.href = 'login.html';
        return;
    }

    // -------------------------
    // Load all employees
    // -------------------------
    const loadEmployees = async () => {
        try {
            const res = await fetch(`${API_PREFIX}/admin/employees`, {
                headers: { 'Authorization': 'Bearer ' + token }
            });

            if (!res.ok) {
                const err = await res.text();
                throw new Error(err || 'Failed to fetch employees');
            }

            const data = await res.json();
            table.innerHTML = '';

            data.forEach(emp => {
                const row = document.createElement('tr');
                row.innerHTML = `
                    <td>${emp.id}</td>
                    <td><input value="${emp.name}" class="form-control name"></td>
                    <td><input value="${emp.email}" class="form-control email"></td>
                    <td><input value="${emp.phone}" class="form-control phone"></td>
                    <td><input value="${emp.position}" class="form-control position"></td>
                    <td>
                        <button class="updateBtn btn btn-sm btn-success">Update</button>
                        <button class="deleteBtn btn btn-sm btn-danger">Delete</button>
                    </td>
                `;
                table.appendChild(row);

                // Update employee
                row.querySelector('.updateBtn').addEventListener('click', async () => {
                    const updatedData = {
                        name: row.querySelector('.name').value,
                        email: row.querySelector('.email').value,
                        phone: row.querySelector('.phone').value,
                        position: row.querySelector('.position').value
                    };

                    try {
                        const res = await fetch(`${API_PREFIX}/admin/employees/${emp.id}`, {
                            method: 'PUT',
                            headers: {
                                'Content-Type': 'application/json',
                                'Authorization': 'Bearer ' + token
                            },
                            body: JSON.stringify(updatedData)
                        });

                        if (!res.ok) {
                            const err = await res.json();
                            alert(err.msg || 'Failed to update employee');
                        } else {
                            loadEmployees();
                        }
                    } catch (err) {
                        console.error(err);
                        alert('Error updating employee');
                    }
                });

                // Delete employee
                row.querySelector('.deleteBtn').addEventListener('click', async () => {
                    if (!confirm('Are you sure you want to delete this employee?')) return;

                    try {
                        const res = await fetch(`${API_PREFIX}/admin/employees/${emp.id}`, {
                            method: 'DELETE',
                            headers: { 'Authorization': 'Bearer ' + token }
                        });

                        if (!res.ok) {
                            const err = await res.json();
                            alert(err.msg || 'Failed to delete employee');
                        } else {
                            loadEmployees();
                        }
                    } catch (err) {
                        console.error(err);
                        alert('Error deleting employee');
                    }
                });
            });

        } catch (err) {
            console.error(err);
            alert('Failed to load employees. Check console for details.');
        }
    };

    // -------------------------
    // Add new employee
    // -------------------------
    addBtn.addEventListener('click', async () => {
        const newEmp = {
            name: document.getElementById('name').value,
            email: document.getElementById('email').value,
            phone: document.getElementById('phone').value,
            position: document.getElementById('position').value
        };

        try {
            const res = await fetch(`${API_PREFIX}/admin/employees`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': 'Bearer ' + token
                },
                body: JSON.stringify(newEmp)
            });

            if (!res.ok) {
                const err = await res.json();
                alert(err.msg || 'Failed to add employee');
            } else {
                // Clear input fields
                document.getElementById('name').value = '';
                document.getElementById('email').value = '';
                document.getElementById('phone').value = '';
                document.getElementById('position').value = '';
                loadEmployees();
            }
        } catch (err) {
            console.error(err);
            alert('Error adding employee');
        }
    });

    // Initial load
    loadEmployees();
});
