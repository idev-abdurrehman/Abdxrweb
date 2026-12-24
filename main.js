// Contact form: validates input, then opens a pre-filled email draft. No data is stored.
const form = document.getElementById('contact-form');
if (form) {
  const fields = [...form.querySelectorAll('input, textarea')];
  const status = document.getElementById('status');

  const errorFor = (el) => {
    const value = el.value.trim();
    if (!value) return `Enter your ${el.name}.`;
    if (el.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(value)) return 'Enter an email like name@example.com.';
    if (el.minLength > 0 && value.length < el.minLength) return `Use at least ${el.minLength} characters.`;
    return '';
  };
  const check = (el) => {
    const message = errorFor(el);
    el.setAttribute('aria-invalid', Boolean(message));
    el.setAttribute('aria-describedby', `${el.id}-error`);
    document.getElementById(`${el.id}-error`).textContent = message;
    return !message;
  };

  fields.forEach((el) => el.addEventListener('input', () => el.hasAttribute('aria-invalid') && check(el)));
  form.addEventListener('submit', (event) => {
    event.preventDefault();
    status.textContent = '';
    const invalid = fields.filter((el) => !check(el));
    if (invalid.length) return invalid[0].focus();

    const { name, email, message } = Object.fromEntries(new FormData(form));
    const subject = encodeURIComponent(`Website enquiry from ${name.trim()}`);
    const body = encodeURIComponent(`${message.trim()}\n\n${name.trim()}\n${email.trim()}`);
    location.href = `mailto:info@abdxr.com?subject=${subject}&body=${body}`;
    status.textContent = 'Send the draft in your email app to finish. If nothing opened, email info@abdxr.com.';
  });
}
