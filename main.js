(() => {
  const toggle = document.querySelector('.menu-toggle');
  const menu = document.querySelector('.mobile-menu');
  if (toggle && menu) {
    toggle.setAttribute('aria-expanded', 'false');
    toggle.addEventListener('click', () => {
      const open = menu.classList.toggle('open');
      toggle.setAttribute('aria-expanded', String(open));
    });
    menu.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
      menu.classList.remove('open'); toggle.setAttribute('aria-expanded', 'false');
    }));
  }
  const observer = 'IntersectionObserver' in window ? new IntersectionObserver(entries => entries.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('revealed'); observer.unobserve(e.target); }
  }), { threshold: .12 }) : null;
  document.querySelectorAll('.showcase-card,.service-card,.solution,.about-copy,.contact-form,.hero-copy,.hero-art,.section-head,.feature,.constellation-copy,.process-card').forEach(el => {
    el.setAttribute('data-reveal', ''); if (observer) observer.observe(el); else el.classList.add('revealed');
  });

  // Gentle pointer-driven 3D tilt on cards and hero panel; disabled for reduced-motion/touch.
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const finePointer = window.matchMedia('(pointer: fine)').matches;
  if (!reduceMotion && finePointer) {
    const tiltTargets = [...document.querySelectorAll('.service-card, .art-panel, .showcase-card')];
    tiltTargets.forEach(el => {
      el.dataset.tilt = 'true';
      el.addEventListener('pointermove', ev => {
        const r = el.getBoundingClientRect();
        const x = (ev.clientX - r.left) / r.width - .5;
        const y = (ev.clientY - r.top) / r.height - .5;
        const scale = el.classList.contains('art-panel') ? 1 : 1;
        const rx = (-y * (el.classList.contains('art-panel') ? 7 : 8)).toFixed(2);
        const ry = (x * (el.classList.contains('art-panel') ? 10 : 10)).toFixed(2);
        el.style.transform = `perspective(1000px) rotateX(${rx}deg) rotateY(${ry}deg) translateZ(${el.classList.contains('art-panel') ? 8 : 5}px) scale(${scale})`;
      });
      el.addEventListener('pointerleave', () => {
        el.style.transform = el.classList.contains('art-panel') ? 'rotateY(-8deg) rotateX(3deg)' : '';
      });
    });
  }

  // Lightweight, responsive constellation canvas (no additional dependency).
  const canvas = document.getElementById('constellation-canvas');
  if (canvas && !reduceMotion) {
    const ctx = canvas.getContext('2d'); let points = [], raf = 0, w = 0, h = 0;
    const resize = () => { const box = canvas.getBoundingClientRect(), dpr = Math.min(window.devicePixelRatio || 1, 2); w = box.width; h = box.height; canvas.width = w*dpr; canvas.height = h*dpr; ctx.setTransform(dpr,0,0,dpr,0,0); points = Array.from({length:Math.max(36,Math.min(78,Math.floor(w/8)))} ,()=>({x:Math.random()*w,y:Math.random()*h,vx:(Math.random()-.5)*.28,vy:(Math.random()-.5)*.28,r:Math.random()*1.5+.7})); };
    resize(); window.addEventListener('resize', resize);
    const draw = () => { ctx.clearRect(0,0,w,h); points.forEach(p=>{p.x+=p.vx;p.y+=p.vy;if(p.x<0||p.x>w)p.vx*=-1;if(p.y<0||p.y>h)p.vy*=-1;}); for(let i=0;i<points.length;i++){for(let j=i+1;j<points.length;j++){const a=points[i],b=points[j],dx=a.x-b.x,dy=a.y-b.y,d=Math.hypot(dx,dy);if(d<105){ctx.strokeStyle=`rgba(89,160,255,${(1-d/105)*.22})`;ctx.lineWidth=.6;ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y);ctx.stroke();}}}points.forEach(p=>{ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,Math.PI*2);ctx.fillStyle='rgba(111,190,255,.8)';ctx.shadowBlur=8;ctx.shadowColor='#45aaff';ctx.fill();ctx.shadowBlur=0;});raf=requestAnimationFrame(draw);}; draw();
    document.addEventListener('visibilitychange',()=>{if(document.hidden)cancelAnimationFrame(raf);else draw();});
  }

  const loader = document.getElementById('site-loader');
  const hideLoader = () => loader?.classList.add('loaded');
  window.addEventListener('load', hideLoader, { once: true });
  setTimeout(hideLoader, 1800);

  const year = document.getElementById('year'); if (year) year.textContent = new Date().getFullYear();
  // Configure the deployed Google Apps Script Web App URL in this constant.
  const EMAIL_ENDPOINT = 'PASTE_GOOGLE_APPS_SCRIPT_WEB_APP_URL_HERE';
  const form = document.getElementById('contact-form'), status = document.getElementById('form-success'), button = form?.querySelector('[type="submit"]');
  if (form) form.addEventListener('submit', async e => {
    e.preventDefault();
    if (!form.reportValidity()) return;
    if (!EMAIL_ENDPOINT.startsWith('https://script.google.com/macros/s/')) {
      status.textContent = 'Email delivery is not configured yet. Please email contact@narayanitechlab.com directly.';
      status.className = 'form-status error'; return;
    }
    const data = new FormData(form); const payload = new URLSearchParams();
    for (const [key, value] of data.entries()) payload.append(key, value);
    payload.append('source', 'Narayani Tech Lab website');
    button.disabled = true; button.textContent = 'Sending enquiry…'; status.textContent = '';
    try {
      // Apps Script accepts URL-encoded requests; no-cors avoids browser preflight.
      await fetch(EMAIL_ENDPOINT, { method: 'POST', mode: 'no-cors', body: payload });
      status.textContent = 'Your enquiry has been submitted. Thank you — we will get back to you soon.';
      status.className = 'form-status success'; form.reset();
    } catch (_) {
      status.textContent = 'Unable to send right now. Please email contact@narayanitechlab.com.';
      status.className = 'form-status error';
    } finally { button.disabled = false; button.innerHTML = 'Send project enquiry <span>↗</span>'; }
  });
})();
