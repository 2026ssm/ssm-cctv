/* ============================================
   Security Systems & More — JavaScript
   Mobile menu, form handling, smooth UX
   ============================================ */

// Open the office chat (Broadvoice / Pidj, answered by the office and by SMS).
// Opens the chat window directly: Broadvoice's own loader script is served
// with the wrong content type, so browsers refuse to run it.
function openOfficeChat() {
  var url = 'https://bubble.broadvoice.com/chat/pc:20e048a5-22ce-5022-b786-1fc5341ee40c/web';
  var height = Math.min(665, window.screen.availHeight - 25);
  var width = 550;
  var top = (window.screen.availHeight / 2) - (height / 2);
  var left = (window.screen.availWidth / 2) - (width / 2);
  var win = window.open(url, '_pidj', 'width=' + width + ',height=' + height + ',left=' + left + ',top=' + top + ',resizable=yes,scrollbars=yes');
  // If a popup blocker stops the window, go to the chat in this tab instead.
  if (!win) { window.location.href = url; }
}

document.addEventListener('DOMContentLoaded', function() {

  // --- Mobile Menu Toggle ---
  const mobileMenuBtn = document.getElementById('mobile-menu-btn');
  const mainNav = document.getElementById('main-nav');

  if (mobileMenuBtn && mainNav) {
    mobileMenuBtn.addEventListener('click', function() {
      const isOpen = mainNav.classList.toggle('open');
      mobileMenuBtn.setAttribute('aria-expanded', isOpen.toString());
    });

    // Close menu when clicking a link
    mainNav.querySelectorAll('.nav-link').forEach(function(link) {
      link.addEventListener('click', function() {
        mainNav.classList.remove('open');
        mobileMenuBtn.setAttribute('aria-expanded', 'false');
      });
    });
  }

  // --- Header scroll behavior ---
  const header = document.getElementById('header');
  let lastScroll = 0;

  window.addEventListener('scroll', function() {
    const currentScroll = window.pageYOffset;

    if (currentScroll > 100) {
      header.style.boxShadow = '0 4px 6px rgba(0,0,0,0.1)';
    } else {
      header.style.boxShadow = '0 1px 3px rgba(0,0,0,0.1)';
    }

    lastScroll = currentScroll;
  }, { passive: true });

  // --- Contact Form Handling ---
  const contactForm = document.getElementById('contact-form');

  if (contactForm) {
    contactForm.addEventListener('submit', async function(e) {
      e.preventDefault();

      const formData = new FormData(contactForm);
      const formId = contactForm.id;

      // Format date and time fields for readability (video request form)
      if (contactForm.querySelector('[name="camera_number"]')) {
        const dateInput = contactForm.querySelector('[name="date"]');
        const startTimeInput = contactForm.querySelector('[name="start_time"]');
        const endTimeInput = contactForm.querySelector('[name="end_time"]');

        if (dateInput && dateInput.value) {
          // Flatpickr sends date as m/d/Y (e.g. "11/20/2026"), parse it correctly
          var dateParts = dateInput.value.split('/');
          var d = new Date(parseInt(dateParts[2]), parseInt(dateParts[0]) - 1, parseInt(dateParts[1]));
          var months = ['January','February','March','April','May','June','July','August','September','October','November','December'];
          formData.set('date', months[d.getMonth()] + ' ' + d.getDate() + ', ' + d.getFullYear());
        }

        if (startTimeInput && startTimeInput.value) {
          // Flatpickr already outputs 12h format with AM/PM (h:i K), no conversion needed
          // Add ET (Eastern Time) label so there's no timezone ambiguity
          var timeVal = startTimeInput.value;
          var cleanStart = (timeVal.indexOf(':') === timeVal.lastIndexOf(':')) ? timeVal : timeVal.substring(0, timeVal.lastIndexOf(':'));
          formData.set('start_time', cleanStart);
        }
        if (endTimeInput && endTimeInput.value) {
          var timeVal2 = endTimeInput.value;
          var cleanEnd = (timeVal2.indexOf(':') === timeVal2.lastIndexOf(':')) ? timeVal2 : timeVal2.substring(0, timeVal2.lastIndexOf(':'));
          formData.set('end_time', cleanEnd);
        }

      }

      // Determine required fields based on which form this is
      // The video-request form shares the same id 'contact-form'
      // but has different fields than the regular contact form
      // Check which fields exist to determine validation
      var required;

      if (contactForm.querySelector('[name="camera_number"]')) {
        // Video request form fields
        required = ['first_name', 'last_name', 'email', 'camera_number', 'date', 'start_time', 'end_time', 'message'];
      } else if (contactForm.querySelector('[name="subject"]')) {
        // Regular contact form fields
        required = ['first_name', 'last_name', 'email', 'subject', 'message'];
      } else {
        // Fallback — validate the most common fields
        required = ['first_name', 'email', 'message'];
      }

      // Clear previous errors
      contactForm.querySelectorAll('.form-error').forEach(function(el) {
        el.classList.remove('form-error');
      });

      // Validate
      let hasErrors = false;

      required.forEach(function(field) {
        const input = contactForm.querySelector('[name="' + field + '"]');
        if (!input || !input.value.trim()) {
          if (input) input.classList.add('form-error');
          hasErrors = true;
        }
      });

      // Email format check
      const emailInput = contactForm.querySelector('[name="email"]');
      if (emailInput && emailInput.value && !isValidEmail(emailInput.value)) {
        emailInput.classList.add('form-error');
        hasErrors = true;
      }

      if (hasErrors) {
        showFormMessage(contactForm, 'Please fill in all required fields.', 'error');
        return;
      }

      // Show disclaimer popup for video request form
      if (contactForm.querySelector('[name="camera_number"]')) {
        var disclaimerConfirmed = await showDisclaimer();
        if (!disclaimerConfirmed) {
          return;
        }
      }

      // Submit to Formspree via fetch
      const submitBtn = contactForm.querySelector('button[type="submit"]');
      const originalText = submitBtn.textContent;
      submitBtn.disabled = true;
      submitBtn.textContent = 'Sending...';

      fetch(contactForm.action, {
        method: 'POST',
        body: formData,
        headers: { 'Accept': 'application/json' }
      })
      .then(function(response) {
        if (response.ok) {
          showFormMessage(contactForm, 'Thank you! Your request has been submitted. We\'ll be in touch within one business day.', 'success');
          contactForm.reset();
        } else {
          throw new Error('Form submission failed');
        }
      })
      .catch(function(error) {
        showFormMessage(contactForm, 'Sorry, there was an error submitting your request. Please try again or call us at (561) 693-2624.', 'error');
      })
      .finally(function() {
        submitBtn.disabled = false;
        submitBtn.textContent = originalText;
      });
    });
  }

  // --- Disclaimer popup for video request form ---
  function showDisclaimer() {
    return new Promise(function(resolve) {
      var modal = document.createElement('div');
      modal.style.cssText = 'position:fixed;inset:0;z-index:100000;background:rgba(0,0,0,0.7);display:flex;align-items:center;justify-content:center;padding:1rem;';
      
      var box = document.createElement('div');
      box.style.cssText = 'background:white;border-radius:12px;padding:2rem;max-width:550px;width:100%;max-height:85vh;overflow-y:auto;box-shadow:0 20px 60px rgba(0,0,0,0.3);';
      
      var heading = document.createElement('h3');
      heading.textContent = 'Please Confirm Before Submitting';
      heading.style.cssText = 'color:var(--primary);font-size:1.25rem;font-weight:700;margin-bottom:1rem;';
      box.appendChild(heading);
      
      var text = document.createElement('p');
      text.textContent = "Please ensure the information you provide is accurate so we can extract the correct video footage for your request. We extract footage based strictly on the details submitted, so our team cannot be held responsible for incorrect dates, times, or camera selections. Please also keep in mind that video storage is limited. Most systems retain between 10 and 45 days of recordings, after which older footage is automatically overwritten. If you require additional footage for this incident in the future, it may no longer be available. If you are unsure of your system's specific retention period, please let us know and we will be happy to check for you.";
      text.style.cssText = 'color:#444;font-size:0.95rem;line-height:1.6;margin-bottom:1.5rem;';
      box.appendChild(text);
      
      var btnRow = document.createElement('div');
      btnRow.style.cssText = 'display:flex;gap:1rem;justify-content:flex-end;';
      
      var cancelBtn = document.createElement('button');
      cancelBtn.textContent = 'Go Back';
      cancelBtn.style.cssText = 'padding:0.6rem 1.5rem;background:transparent;border:2px solid #ccc;color:#666;border-radius:8px;font-size:0.9rem;font-weight:600;cursor:pointer;';
      cancelBtn.onclick = function() {
        document.body.removeChild(modal);
        resolve(false);
      };
      
      var confirmBtn = document.createElement('button');
      confirmBtn.textContent = 'I Confirm, Submit Request';
      confirmBtn.style.cssText = 'padding:0.6rem 1.5rem;background:var(--primary);border:none;color:white;border-radius:8px;font-size:0.9rem;font-weight:600;cursor:pointer;';
      confirmBtn.onclick = function() {
        document.body.removeChild(modal);
        resolve(true);
      };
      
      btnRow.appendChild(cancelBtn);
      btnRow.appendChild(confirmBtn);
      box.appendChild(btnRow);
      modal.appendChild(box);
      document.body.appendChild(modal);
      
      // Close on backdrop click
      modal.addEventListener('click', function(e) {
        if (e.target === modal) {
          document.body.removeChild(modal);
          resolve(false);
        }
      });
    });
  }

  // --- Email validation helper ---
  function isValidEmail(email) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
  }

  // --- Time format helper ---
  // Converts 24h "17:00" to 12h "5:00 PM"
  function formatTime(time24) {
    var parts = time24.split(':');
    var hours = parseInt(parts[0], 10);
    var minutes = parts[1];
    var period = hours >= 12 ? 'PM' : 'AM';
    var hours12 = hours % 12;
    if (hours12 === 0) hours12 = 12;
    return hours12 + ':' + minutes + ' ' + period;
  }

  // --- Form message display ---
  function showFormMessage(form, message, type) {
    // Remove existing message
    const existing = form.querySelector('.form-message');
    if (existing) existing.remove();

    const msg = document.createElement('div');
    msg.className = 'form-message';
    msg.setAttribute('role', 'alert');

    if (type === 'success') {
      msg.style.cssText = 'padding: 1rem; margin-bottom: 1rem; background: #dcfce7; color: #166534; border: 1px solid #86efac; border-radius: 8px; font-weight: 500;';
    } else {
      msg.style.cssText = 'padding: 1rem; margin-bottom: 1rem; background: #fee2e2; color: #991b1b; border: 1px solid #fca5a5; border-radius: 8px; font-weight: 500;';
    }

    msg.textContent = message;
    form.insertBefore(msg, form.firstChild);

    // Scroll to message
    msg.scrollIntoView({ behavior: 'smooth', block: 'center' });

    // Auto-remove success message after 8 seconds
    if (type === 'success') {
      setTimeout(function() {
        if (msg.parentNode) msg.remove();
      }, 8000);
    }
  }

  // --- Smooth scroll for anchor links ---
  document.querySelectorAll('a[href^="#"]').forEach(function(anchor) {
    anchor.addEventListener('click', function(e) {
      const targetId = this.getAttribute('href');
      if (targetId === '#' || targetId === '#page') return;

      const target = document.querySelector(targetId);
      if (target) {
        e.preventDefault();
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    });
  });

  // --- Homepage quick lead form ---
  const quickForm = document.getElementById('quick-lead-form');

  if (quickForm) {
    quickForm.addEventListener('submit', function(e) {
      e.preventDefault();

      quickForm.querySelectorAll('.form-error').forEach(function(el) {
        el.classList.remove('form-error');
      });

      var hasErrors = false;
      ['name', 'phone', 'subject'].forEach(function(field) {
        var input = quickForm.querySelector('[name="' + field + '"]');
        if (!input || !input.value.trim()) {
          if (input) input.classList.add('form-error');
          hasErrors = true;
        }
      });

      // Need at least 10 digits for a callback number
      var phoneInput = quickForm.querySelector('[name="phone"]');
      if (phoneInput && phoneInput.value.trim() && phoneInput.value.replace(/\D/g, '').length < 10) {
        phoneInput.classList.add('form-error');
        hasErrors = true;
      }

      if (hasErrors) {
        showFormMessage(quickForm, quickForm.querySelector('select[name="subject"]')
          ? 'Please enter your name, a 10-digit phone number, and what you need help with.'
          : 'Please enter your name and a 10-digit phone number.', 'error');
        return;
      }

      var submitBtn = quickForm.querySelector('button[type="submit"]');
      var originalText = submitBtn.textContent;
      submitBtn.disabled = true;
      submitBtn.textContent = 'Sending...';

      fetch(quickForm.action, {
        method: 'POST',
        body: new FormData(quickForm),
        headers: { 'Accept': 'application/json' }
      })
      .then(function(response) {
        if (!response.ok) throw new Error('Form submission failed');
        showFormMessage(quickForm, 'Thanks! We\'ll call you back within one business day.', 'success');
        quickForm.reset();
      })
      .catch(function() {
        showFormMessage(quickForm, 'Sorry, something went wrong. Please call us at (561) 693-2624.', 'error');
      })
      .finally(function() {
        submitBtn.disabled = false;
        submitBtn.textContent = originalText;
      });
    });
  }

  // --- System self-check (/system-check) ---
  // Scores in the browser. Nothing is sent unless the visitor submits the form.
  const checkForm = document.getElementById('system-check');

  if (checkForm) {
    const result = document.getElementById('sc-result');
    const errorBox = document.getElementById('sc-error');

    checkForm.addEventListener('submit', function(e) {
      e.preventDefault();
      var gaps = [];
      var answers = [];
      var firstMissing = null;

      checkForm.querySelectorAll('.sc-question').forEach(function(q) {
        var picked = q.querySelector('input:checked');
        q.classList.toggle('sc-missing', !picked);
        if (!picked) {
          firstMissing = firstMissing || q;
          return;
        }
        answers.push(q.dataset.short + ': ' + picked.value);
        if (picked.dataset.gap === '1') gaps.push(q);
      });

      if (firstMissing) {
        errorBox.textContent = 'Please answer all five questions to see your result.';
        errorBox.hidden = false;
        firstMissing.querySelector('input').focus();
        return;
      }
      errorBox.hidden = true;

      var level = gaps.length === 0 ? 'good' : gaps.length <= 2 ? 'gaps' : 'risk';
      var text = {
        good: ['Looks good', 'Your answers show no obvious gaps. Repeat these checks every month, because systems can fail without any warning.'],
        gaps: ['Some gaps', 'Your system may be working, but your answers show ' + (gaps.length === 1 ? 'one thing' : 'two things') + ' that could leave you without footage or control when it matters.'],
        risk: ['At risk', 'Your answers show ' + gaps.length + ' of 5 areas that need attention. You could find out your system was not protecting you only after something happens.']
      }[level];

      document.getElementById('sc-verdict').className = 'sc-verdict sc-' + level;
      var title = document.getElementById('sc-title');
      title.textContent = text[0];
      document.getElementById('sc-summary').textContent = text[1];

      var list = document.getElementById('sc-gaps');
      list.textContent = '';
      gaps.forEach(function(q) {
        var li = document.createElement('li');
        var strong = document.createElement('strong');
        strong.textContent = q.dataset.short;
        li.appendChild(strong);
        li.appendChild(document.createTextNode(': ' + q.dataset.why));
        list.appendChild(li);
      });
      document.getElementById('sc-gaps-wrap').hidden = gaps.length === 0;

      document.getElementById('sc-field-result').value = text[0] + ' (' + gaps.length + ' of 5 need attention)';
      document.getElementById('sc-field-answers').value = answers.join('\n');

      checkForm.hidden = true;
      result.hidden = false;
      title.focus({ preventScroll: true });
      result.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });

    document.getElementById('sc-restart').addEventListener('click', function() {
      checkForm.reset();
      result.hidden = true;
      checkForm.hidden = false;
      checkForm.querySelector('input').focus({ preventScroll: true });
      checkForm.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
  }

  // --- Active nav link highlighting ---
  // Compare pages by name, ignoring a leading slash and any .html extension,
  // so "/about", "about.html" and "/about.html" all match the About link.
  function pageName(path) {
    var name = (path || '').split('#')[0].split('?')[0].split('/').pop().replace(/\.html$/, '');
    return name === '' || name === 'index' ? 'index' : name;
  }
  const currentPath = pageName(window.location.pathname);
  const navLinks = document.querySelectorAll('.nav-link');

  navLinks.forEach(function(link) {
    const href = link.getAttribute('href');
    if (pageName(href) === currentPath) {
      link.classList.add('active');
    }
  });

});
