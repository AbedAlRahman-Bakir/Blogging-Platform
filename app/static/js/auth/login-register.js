

// JavaScript for client-side validation and interactivity

(() => {
  "use strict";
  const forms = document.querySelectorAll(".needs-validation");

  Array.from(forms).forEach((form) => {
    form.addEventListener(
      "submit",
      (event) => {
        const password = document.getElementById("registerPassword");
        const confirm_password = document.getElementById(
          "registerRepeatPassword"
        );
        const feedback = document.getElementById("confirmPasswordFeedback");

        let valid = form.checkValidity();

        // Custom password match check
        if (password.value !== confirm_password.value) {
          valid = false;
          confirm_password.classList.add("is-invalid");
          feedback.textContent = "Passwords do not match.";
        } else {
          confirm_password.classList.remove("is-invalid");
        }

        if (!valid) {
          event.preventDefault();
          event.stopPropagation();
        }

        form.classList.add("was-validated");
      },
      false
    );
  });
})();

// Switch to Register tab when "Register" link is clicked
document.getElementById("go-register").addEventListener("click", function (e) {
  e.preventDefault();
  const registerTabTrigger = document.getElementById("pills-register-tab"); // the nav <a>
  const tab = new bootstrap.Tab(registerTabTrigger);
  tab.show();
});

// Login form event listener
try {
  document.querySelector(".loginForm").addEventListener("submit", async (e) => {
    e.preventDefault();

    const email = e.target.querySelector("#loginName").value;
    const password = e.target.querySelector("#loginPassword").value;

    const data = {
      email: email,
      password: password,
    };

    const res = await fetch("/auth/login", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(data),
    });
    const result = await res.json();

    if (res.status === 200) {
      window.location.href = "/dashboard";
    } else if (res.status === 401) {
      alert(result.error || "Invalid email or password");
    } else {
      // ❌ Other backend error (400, 500, etc.)
      alert(result.error || "Something went wrong. Try again.");
    }
  });
} catch (err) {
  // ❌ Network or unexpected error
  console.error("Error:", err);
  alert("Could not connect to server. Please try again later.");
}

// Register form event listener

try {
  document
    .querySelector(".registerForm")
    .addEventListener("submit", async (e) => {
      e.preventDefault();

      const username = e.target.querySelector("#registerUsername").value;
      const email = e.target.querySelector("#registerEmail").value;
      const password = e.target.querySelector("#registerPassword").value;
      const confirm_password = e.target.querySelector(
        "#registerRepeatPassword"
      ).value;

      const data = {
        username: username,
        email: email,
        password: password,
        confirm_password: confirm_password,
      };

      const res = await fetch("/auth/register", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(data),
      });
      const result = await res.json();
      if (res.status == 201) {
        alert(res.message || "Registration successfull");
        let loginTab = document.querySelector("#pills-login-tab");
        let tab = new bootstrap.Tab(loginTab);
        tab.show();
      } else if (res.status === 400 && result.errors) {
        // ❌ Validation errors (e.g. invalid email, weak password, etc.)
        console.log(result.errors);
        alert(
          "Fix the following errors:\n" + JSON.stringify(result.errors, null, 2)
        );
      } else {
        // ❌ Other backend error (like duplicate email, 500, etc.)
        alert(result.error || "Something went wrong. Try again.");
      }
    });
} catch (err) {
  // ❌ Network or unexpected error
  console.error("Error:", err);
  alert("Could not connect to server. Please try again later.");
}
