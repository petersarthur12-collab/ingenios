// INGENIOS — comportements partagés du site (FR + EN)
(function () {
  // ---------------------------------------------------------------------------
  // CONFIGURATION DES FORMULAIRES
  // FORM_ENDPOINT : URL du service qui reçoit les messages (ex. Formspree :
  //   'https://formspree.io/f/XXXXXXXX'). À renseigner par INGENIOS / le développeur.
  // Tant qu'elle est vide, le formulaire ouvre la messagerie de l'utilisateur avec
  // un message pré-rempli adressé à CONTACT_EMAIL (aucun message n'est « perdu »).
  // ---------------------------------------------------------------------------
  var FORM_ENDPOINT = '';
  var CONTACT_EMAIL = 'contact@ingenios.com';

  var LANG = (document.documentElement.lang || 'fr').slice(0, 2) === 'en' ? 'en' : 'fr';
  var I18N = {
    fr: {
      sending: 'Envoi en cours…', openedTitle: 'Presque terminé',
      opened: "Votre messagerie s'ouvre avec votre message pré-rempli : il ne reste qu'à l'envoyer pour finaliser votre demande.",
      sentTitle: 'Message envoyé', sent: 'Merci, nous revenons vers vous très rapidement.',
      fail: "L'envoi a échoué. Merci de réessayer ou d'écrire à " + CONTACT_EMAIL + '.',
      nlOk: 'Merci ! Votre inscription est bien enregistrée.', nlOpened: "Votre messagerie s'ouvre pour confirmer votre inscription : il suffit d'envoyer le message.",
      nlBad: 'Merci d\'indiquer un email valide.', nlSubject: 'Inscription à la newsletter INGENIOS',
      subject: 'Demande de contact', name: 'Nom', email: 'Email', phone: 'Téléphone', area: 'Domaine concerné', message: 'Message'
    },
    en: {
      sending: 'Sending…', openedTitle: 'Almost done',
      opened: 'Your email app is opening with your message pre-filled: just send it to complete your request.',
      sentTitle: 'Message sent', sent: "Thank you, we'll be in touch very soon.",
      fail: 'Sending failed. Please try again or write to ' + CONTACT_EMAIL + '.',
      nlOk: 'Thank you! Your subscription has been registered.', nlOpened: 'Your email app is opening to confirm your subscription: just send the message.',
      nlBad: 'Please enter a valid email.', nlSubject: 'INGENIOS newsletter subscription',
      subject: 'Contact request', name: 'Name', email: 'Email', phone: 'Phone', area: 'Area of interest', message: 'Message'
    }
  }[LANG];

  // Envoi : service externe si configuré, sinon repli « mailto ». Retourne une promesse { mode: 'sent' | 'mailto' }.
  function sendMessage(fields, subject) {
    if (FORM_ENDPOINT) {
      var payload = { _subject: subject };
      Object.keys(fields).forEach(function (k) { payload[k] = fields[k]; });
      return fetch(FORM_ENDPOINT, {
        method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify(payload)
      }).then(function (res) {
        if (!res.ok) throw new Error('HTTP ' + res.status);
        return { mode: 'sent' };
      });
    }
    var body = Object.keys(fields).map(function (k) { return k + ' : ' + fields[k]; }).join('\n');
    window.location.href = 'mailto:' + CONTACT_EMAIL + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
    return Promise.resolve({ mode: 'mailto' });
  }
  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  function setError(id, on) { var el = document.getElementById(id); if (el) el.classList.toggle('error', on); }
  function showStatus(el, text, cls) { if (!el) return; el.textContent = text; el.className = 'form-status show ' + (cls || ''); }

  // Menu mobile
  var burger = document.getElementById('burger');
  var menu = document.getElementById('mainMenu');
  if (burger && menu) {
    burger.addEventListener('click', function () {
      var open = menu.classList.toggle('open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    menu.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () { menu.classList.remove('open'); });
    });
  }

  // Modale de contact rapide (tous les boutons « Nous contacter » / « Demander un devis » / « Parlons de votre projet »)
  var overlay = document.getElementById('contactOverlay');
  if (overlay) {
    var closeBtn = document.getElementById('contactClose');
    var form = document.getElementById('contactForm');
    var formWrap = document.getElementById('contactFormWrap');
    var success = document.getElementById('contactSuccess');
    var status = document.getElementById('contactStatus');
    var submitBtn = document.getElementById('contactSubmit');
    var submitLabel = submitBtn ? submitBtn.textContent : '';

    function openModal(subject) {
      overlay.classList.add('open');
      overlay.setAttribute('aria-hidden', 'false');
      document.body.style.overflow = 'hidden';
      formWrap.style.display = '';
      success.style.display = 'none';
      status.className = 'form-status';
      status.textContent = '';
      var sujetField = document.getElementById('c-sujet');
      if (sujetField) sujetField.value = subject || '';
      var first = document.getElementById('c-nom'); if (first) setTimeout(function () { first.focus(); }, 50);
    }
    function closeModal() {
      overlay.classList.remove('open');
      overlay.setAttribute('aria-hidden', 'true');
      document.body.style.overflow = '';
    }
    document.querySelectorAll('.js-contact').forEach(function (btn) {
      btn.addEventListener('click', function (e) {
        e.preventDefault();
        openModal(btn.getAttribute('data-subject'));
      });
    });
    if (closeBtn) closeBtn.addEventListener('click', closeModal);
    overlay.addEventListener('click', function (e) { if (e.target === overlay) closeModal(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && overlay.classList.contains('open')) closeModal(); });

    if (form) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        var nom = document.getElementById('c-nom').value.trim();
        var email = document.getElementById('c-email').value.trim();
        var msg = document.getElementById('c-msg').value.trim();
        var sujet = (document.getElementById('c-sujet') || {}).value || '';
        var emailOk = EMAIL_RE.test(email);
        setError('f-nom', !nom); setError('f-email', !emailOk); setError('f-msg', !msg);
        if (!nom || !emailOk || !msg) return;

        submitBtn.disabled = true; submitBtn.textContent = '…';
        var fields = {}; fields[I18N.name] = nom; fields[I18N.email] = email;
        if (sujet) fields[I18N.area] = sujet;
        fields[I18N.message] = msg;
        sendMessage(fields, I18N.subject + (sujet ? ' — ' + sujet : '')).then(function (r) {
          success.querySelector('h3').textContent = r.mode === 'sent' ? I18N.sentTitle : I18N.openedTitle;
          success.querySelector('.sub').textContent = r.mode === 'sent' ? I18N.sent : I18N.opened;
          formWrap.style.display = 'none'; success.style.display = '';
        }).catch(function () {
          showStatus(status, I18N.fail, 'ko');
        }).then(function () { submitBtn.disabled = false; submitBtn.textContent = submitLabel; });
      });
    }
    var againBtn = document.getElementById('contactAgain');
    if (againBtn) {
      againBtn.addEventListener('click', function () {
        form.reset();
        ['f-nom', 'f-email', 'f-msg'].forEach(function (id) { setError(id, false); });
        formWrap.style.display = '';
        success.style.display = 'none';
      });
    }
  }

  // Formulaire de la page Contact (dédiée)
  var pageForm = document.getElementById('pageContactForm');
  if (pageForm) {
    var pBtn = document.getElementById('pageFormSubmit');
    var pLabel = pBtn.textContent;
    var pStatus = document.getElementById('pageFormStatus');
    pageForm.addEventListener('submit', function (e) {
      e.preventDefault();
      var nom = document.getElementById('p-nom').value.trim();
      var email = document.getElementById('p-email').value.trim();
      var msg = document.getElementById('p-msg').value.trim();
      var tel = (document.getElementById('p-tel') || {}).value || '';
      var area = (document.getElementById('p-sujet') || {}).value || '';
      var emailOk = EMAIL_RE.test(email);
      setError('pf-nom', !nom); setError('pf-email', !emailOk); setError('pf-msg', !msg);
      if (!nom || !emailOk || !msg) return;
      pBtn.disabled = true; pBtn.textContent = '…';
      var fields = {}; fields[I18N.name] = nom; fields[I18N.email] = email;
      if (tel.trim()) fields[I18N.phone] = tel.trim();
      if (area) fields[I18N.area] = area;
      fields[I18N.message] = msg;
      sendMessage(fields, I18N.subject + (area ? ' — ' + area : '')).then(function (r) {
        var ok = document.getElementById('pageFormSuccess');
        ok.querySelector('h3').textContent = r.mode === 'sent' ? I18N.sentTitle : I18N.openedTitle;
        ok.querySelector('p').textContent = r.mode === 'sent' ? I18N.sent : I18N.opened;
        pageForm.style.display = 'none'; ok.style.display = '';
      }).catch(function () {
        showStatus(pStatus, I18N.fail, 'ko');
      }).then(function () { pBtn.disabled = false; pBtn.textContent = pLabel; });
    });
  }

  // Newsletter (Actualités / Insights)
  var nl = document.getElementById('newsletterForm');
  if (nl) {
    var nlStatus = document.getElementById('newsletterStatus');
    nl.addEventListener('submit', function (e) {
      e.preventDefault();
      var input = nl.querySelector('input[type=email]');
      var email = input.value.trim();
      if (!EMAIL_RE.test(email)) { showStatus(nlStatus, I18N.nlBad, 'ko'); return; }
      var btn = nl.querySelector('button'); btn.disabled = true;
      var fields = {}; fields[I18N.email] = email;
      sendMessage(fields, I18N.nlSubject).then(function (r) {
        showStatus(nlStatus, r.mode === 'sent' ? I18N.nlOk : I18N.nlOpened, 'ok');
        if (r.mode === 'sent') input.value = '';
      }).catch(function () { showStatus(nlStatus, I18N.fail, 'ko'); })
        .then(function () { btn.disabled = false; });
    });
  }

  // Marqueur JS
  document.documentElement.classList.add('js');

  // Héro : diaporama en fondu enchaîné (défilement automatique toujours actif ;
  // seul le zoom est retiré si l'utilisateur a demandé à réduire les animations)
  var slider = document.querySelector('[data-slider]');
  if (slider) {
    var slides = slider.querySelectorAll('.slide');
    var dots = slider.querySelectorAll('.dot');
    var idx = 0, timer = null;
    var show = function (n) {
      idx = (n + slides.length) % slides.length;
      slides.forEach(function (s, i) { s.classList.toggle('is-active', i === idx); });
      dots.forEach(function (d, i) { d.classList.toggle('is-active', i === idx); });
    };
    var start = function () { if (!timer) timer = setInterval(function () { show(idx + 1); }, 5200); };
    var stop = function () { clearInterval(timer); timer = null; };
    dots.forEach(function (d, i) { d.addEventListener('click', function () { show(i); stop(); start(); }); });
    slider.addEventListener('mouseenter', stop);
    slider.addEventListener('mouseleave', start);
    slider.addEventListener('focusin', stop);
    slider.addEventListener('focusout', start);
    document.addEventListener('visibilitychange', function () { document.hidden ? stop() : start(); });
    start();
  }
})();
