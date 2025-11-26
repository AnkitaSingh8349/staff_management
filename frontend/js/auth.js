document.addEventListener('DOMContentLoaded', () => {
    const loginForm = document.getElementById('loginForm');
    const signupForm = document.getElementById('signupForm');
    const tokenKey = 'token';

    // ---------- LOGIN ----------
    if (loginForm) {
        loginForm.addEventListener('submit', async e => {
            e.preventDefault();

            const email = document.getElementById('loginEmail').value.trim();
            const password = document.getElementById('loginPassword').value.trim();

            if (!email || !password) {
                alert("Please enter both email and password.");
                return;
            }

            try {
                const res = await fetch('/api/login', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ email, password })
                });

                const data = await res.json();

                if (res.ok) {
                    // Store tokens and employee ID
                    localStorage.setItem(tokenKey, data.token);
                    localStorage.setItem('employee_id', data.employee_id);
                    localStorage.setItem('email', email);

                    // Role-based redirect (admin vs user)
                    if (email === 'admin@ajx.com') {
                        localStorage.setItem('role', 'admin');
                        window.location.href = 'admin_employees.html';
                    } else {
                        localStorage.setItem('role', 'user');
                        window.location.href = 'dashboard.html';
                    }

                } else {
                    alert(data.msg || `Login failed (Status: ${res.status})`);
                }

            } catch (err) {
                console.error("Login error:", err);
                alert("Server error. Try again.");
            }
        });
    }

    // ---------- SIGNUP ----------
    if (signupForm) {
        signupForm.addEventListener('submit', async e => {
            e.preventDefault();

            const name = document.getElementById('signupName').value.trim();
            const email = document.getElementById('signupEmail').value.trim();
            const password = document.getElementById('signupPassword').value.trim();

            if (!name || !email || !password) {
                alert("Please fill all fields.");
                return;
            }

            try {
                const res = await fetch('/api/signup', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ name, email, password })
                });

                const data = await res.json();

                if (res.ok) {
                    alert("Signup successful! Please login.");
                    window.location.href = 'login.html';
                } else {
                    alert(data.msg || `Signup failed (Status: ${res.status})`);
                }
            } catch (err) {
                console.error("Signup error:", err);
                alert("Server error. Try again.");
            }
        });
    }
});
