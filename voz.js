/* Voz del asistente: dictado (micrófono) y lectura en voz alta. Se ejecuta una sola vez en la página. */
(function () {
  if (window.__upq) return;
  const d = document;
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;

  const btn = d.createElement('button');
  btn.id = 'upq-mic'; btn.type = 'button';
  btn.title = 'Preguntar con la voz'; btn.setAttribute('aria-label', 'Preguntar con la voz');
  btn.innerHTML = '<svg viewBox="0 0 24 24"><path d="M12 15a3 3 0 0 0 3-3V6a3 3 0 0 0-6 0v6a3 3 0 0 0 3 3zm5-3a5 5 0 0 1-10 0H5a7 7 0 0 0 6 6.92V22h2v-3.08A7 7 0 0 0 19 12h-2z"/></svg>';
  d.body.appendChild(btn);

  const aviso = d.createElement('div');
  aviso.id = 'upq-aviso'; aviso.setAttribute('role', 'status');
  d.body.appendChild(aviso);
  let tAviso = null;
  function mostrar(texto, fijo) {
    clearTimeout(tAviso);
    aviso.textContent = texto;
    aviso.style.display = texto ? 'block' : 'none';
    if (texto && !fijo) tAviso = setTimeout(() => { aviso.style.display = 'none'; }, 4500);
  }

  function ubicar() {
    const caja = d.querySelector('[data-testid="stChatInput"]');
    if (!caja) { btn.style.display = 'none'; return; }
    const r = caja.getBoundingClientRect();
    btn.style.display = 'flex';
    btn.style.top = (r.top + (r.height - 40) / 2) + 'px';
    btn.style.left = (r.right - 40 - 54) + 'px';
  }
  setInterval(ubicar, 400);
  window.addEventListener('resize', ubicar);

  function enviar(texto) {
    const ta = d.querySelector('[data-testid="stChatInputTextArea"]') || d.querySelector('[data-testid="stChatInput"] textarea');
    if (!ta) return;
    Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set.call(ta, texto);
    ta.dispatchEvent(new Event('input', { bubbles: true }));
    setTimeout(() => {
      const b = d.querySelector('[data-testid="stChatInputSubmitButton"]');
      if (b) b.click();
    }, 200);
  }

  let rec = null, activo = false;
  btn.addEventListener('click', () => {
    if (!SR) { mostrar('Tu navegador no permite dictado por voz. Usa Chrome o Edge.'); return; }
    if (activo && rec) { rec.stop(); return; }
    if (window.speechSynthesis) window.speechSynthesis.cancel();
    rec = new SR();
    rec.lang = window.__upqLang || 'es-MX';
    rec.interimResults = true;
    rec.maxAlternatives = 1;
    let final = '';
    rec.onstart = () => { activo = true; btn.classList.add('on'); mostrar('Escuchando… habla ahora', true); };
    rec.onresult = (e) => {
      let parcial = '';
      for (let i = e.resultIndex; i < e.results.length; i++) {
        parcial += e.results[i][0].transcript;
        if (e.results[i].isFinal) final += e.results[i][0].transcript;
      }
      mostrar('Escuchando: ' + (final || parcial), true);
    };
    rec.onerror = (e) => {
      const msg = e.error === 'not-allowed' ? 'Permite el micrófono en tu navegador para usar la voz.'
        : e.error === 'no-speech' ? 'No escuché nada. Intenta de nuevo.'
        : 'No se pudo usar el micrófono (' + e.error + ').';
      mostrar(msg);
    };
    rec.onend = () => {
      activo = false; btn.classList.remove('on');
      if (final.trim()) { mostrar(''); enviar(final.trim()); }
      else if (aviso.textContent.startsWith('Escuchando')) mostrar('No escuché nada. Intenta de nuevo.');
    };
    try { rec.start(); } catch (err) { mostrar('No se pudo iniciar el micrófono.'); }
  });

    let turno = 0;
  function marcar(quien, on) {
    const el = d.querySelector('.lado.' + quien);
    if (el) el.classList.toggle('hablando', on);
  }
  function hablar(lista) {
    const s = window.speechSynthesis;
    if (!s) return;
    s.cancel();
    const t = ++turno;
    d.querySelectorAll('.lado.hablando').forEach(e => e.classList.remove('hablando'));
    const voces = s.getVoices().filter(v => v.lang && v.lang.toLowerCase().startsWith('es'));
    const voz = voces.find(v => v.lang.toLowerCase() === (window.__upqLang || 'es-mx').toLowerCase()) || voces[0];
    lista.forEach(m => {
      const u = new SpeechSynthesisUtterance(m.texto);
      u.lang = window.__upqLang || 'es-MX';
      if (voz) u.voice = voz;
      u.pitch = m.quien === 'poli' ? 1.35 : 0.8;
      u.rate = 1.02;
      u.onstart = () => { if (t === turno) marcar(m.quien, true); };
      u.onend = u.onerror = () => { if (t === turno) marcar(m.quien, false); };
      s.speak(u);
    });
  }
  function detener() {
    turno++;
    if (window.speechSynthesis) window.speechSynthesis.cancel();
    d.querySelectorAll('.lado.hablando').forEach(e => e.classList.remove('hablando'));
  }
  function bajar() {
    const el = d.querySelector('[data-testid="stMain"]') || d.querySelector('section.main');
    if (el) el.scrollTo({ top: el.scrollHeight, behavior: 'smooth' });
  }
  window.__upq = { hablar, detener, bajar };
})();