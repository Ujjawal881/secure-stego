// REGISTER
function register() {
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    if (!username || !password) {
        alert("Fill all fields");
        return;
    }

    const user = {
        username: username,
        password: password
    };

    localStorage.setItem("user", JSON.stringify(user));

    alert("Registered Successfully!");
    window.location.href = "login.html";
}

// LOGIN
function login() {
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    const storedUser = JSON.parse(localStorage.getItem("user"));

    if (!storedUser) {
        alert("No user found. Please register.");
        return;
    }

    if (username === storedUser.username && password === storedUser.password) {
        localStorage.setItem("loggedIn", true);
        window.location.href = "dashboard.html";
    } else {
        alert("Invalid credentials");
    }
}

// LOGOUT
function logout() {
    localStorage.removeItem("loggedIn");
    window.location.href = "login.html";
}

// PROTECT DASHBOARD
if (window.location.pathname.includes("dashboard.html")) {
    const isLoggedIn = localStorage.getItem("loggedIn");

    if (!isLoggedIn) {
        window.location.href = "login.html";
    }
}