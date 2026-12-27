(function () {
  var form = document.getElementById("contact-form");
  if (!form) return;

  var status = document.getElementById("form-status");
  var config = window.IBF_FORM || {};
  var placeholder = !config.accessKey || config.accessKey === "YOUR_WEB3FORMS_ACCESS_KEY";

  function showStatus(kind, message) {
    status.className = "form-status show " + kind;
    status.textContent = message;
  }

  if (placeholder) {
    showStatus(
      "notice",
      "Preview mode: add the Web3Forms access key in js/form-config.js before this form can send messages."
    );
  }

  function setInvalid(field, invalid) {
    field.classList.toggle("invalid", invalid);
    var input = field.querySelector("input, textarea");
    if (input) input.setAttribute("aria-invalid", invalid ? "true" : "false");
  }

  function validEmail(value) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);
  }

  function validPhone(value) {
    var digits = value.replace(/\D/g, "");
    return digits.length >= 10 && digits.length <= 15;
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();

    var first = form.querySelector("#first-name");
    var last = form.querySelector("#last-name");
    var phone = form.querySelector("#phone");
    var email = form.querySelector("#email");
    var message = form.querySelector("#message");
    var honey = form.querySelector("#company");

    var checks = [
      [first.closest(".field"), first.value.trim().length > 0],
      [last.closest(".field"), last.value.trim().length > 0],
      [phone.closest(".field"), validPhone(phone.value.trim())],
      [email.closest(".field"), validEmail(email.value.trim())]
    ];

    var ok = true;
    checks.forEach(function (pair) {
      setInvalid(pair[0], !pair[1]);
      if (!pair[1]) ok = false;
    });

    if (!ok) {
      showStatus("err", "Please fill in the required fields with a valid phone number and email.");
      return;
    }

    if (honey && honey.value) {
      showStatus("ok", config.successMessage || "Thank you. Your message was sent, and we will be in touch soon.");
      return;
    }

    if (placeholder) {
      showStatus(
        "notice",
        "Preview mode: the form looks good, but messages are not sent until the Web3Forms access key is added."
      );
      return;
    }

    var button = form.querySelector('button[type="submit"]');
    button.disabled = true;
    showStatus("notice", "Sending...");

    var payload = {
      access_key: config.accessKey,
      subject: "New Contact Form Message - Indian Bible Fellowship",
      from_name: "Indian Bible Fellowship Website",
      replyto: email.value.trim(),
      first_name: first.value.trim(),
      last_name: last.value.trim(),
      phone: phone.value.trim(),
      email: email.value.trim(),
      message: message.value.trim()
    };

    fetch(config.endpoint || "https://api.web3forms.com/submit", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Accept: "application/json"
      },
      body: JSON.stringify(payload)
    })
      .then(function (response) {
        return response.json().then(function (data) {
          return { ok: response.ok && data && data.success, data: data };
        });
      })
      .then(function (result) {
        if (!result.ok) {
          throw new Error((result.data && result.data.message) || "Unable to send");
        }
        showStatus("ok", config.successMessage || "Thank you. Your message was sent, and we will be in touch soon.");
        form.reset();
      })
      .catch(function () {
        showStatus("err", "Sorry, the message could not be sent. Please try again or email indianbiblefellowship@gmail.com.");
      })
      .finally(function () {
        button.disabled = false;
      });
  });
})();
