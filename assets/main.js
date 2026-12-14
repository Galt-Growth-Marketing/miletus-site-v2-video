// Miletus - interacoes do site estatico
// Seguranca: se qualquer coisa falhar, mostra todo o conteudo (nada fica escondido)
const revealAll = () => {
  document.documentElement.classList.remove('js');
  document.querySelectorAll('.rv,.rv-img,.words,.zoom-in,.nc').forEach(e => e.classList.add('in'));
};
window.addEventListener('error', revealAll);
document.documentElement.classList.add('js');

function waitForImage(image) {
  return new Promise((resolve, reject) => {
    function settle() {
      image.removeEventListener('load', settle);
      image.removeEventListener('error', settle);
      if (!image.naturalWidth) return reject(new Error('Imagem indisponível'));
      // decode() evita o piscar na troca, mas nunca bloqueia a foto que já carregou.
      if (typeof image.decode === 'function') image.decode().catch(() => {}).then(resolve);
      else resolve();
    }
    if (image.complete) settle();
    else {
      image.addEventListener('load', settle);
      image.addEventListener('error', settle);
    }
  });
}

// Galerias das fichas, com setas, teclado e gesto de arrastar.
document.querySelectorAll('.gallery').forEach(gallery => {
  const view = gallery.querySelector('.gview');
  const images = Array.from(view.querySelectorAll('img'));
  if (images.length < 2) return;

  const count = gallery.querySelector('.gcount');
  const caption = gallery.querySelector('.gcaption');
  const unavailable = new Set();
  let current = 0;
  let target = 0;
  let request = 0;
  let touchStart;
  const load = index => {
    const image = images[index];
    if (image && !image.hasAttribute('src') && image.dataset.src) image.src = image.dataset.src;
  };
  // Baixa antes as fotos vizinhas, para a troca ser imediata ao clicar.
  const preload = (from, direction) => {
    const n = images.length;
    load((from + direction + n) % n);
    load((from + 2 * direction + n) % n);
    load((from - direction + n) % n);
  };
  const move = async direction => {
    const change = ++request;
    for (let attempt = 0; attempt < images.length; attempt += 1) {
      target = (target + direction + images.length) % images.length;
      const next = target;
      if (next === current) return;
      if (unavailable.has(next)) continue;

      const image = images[next];
      load(next);
      gallery.classList.add('is-loading');
      try {
        await waitForImage(image);
      } catch {
        if (change !== request) return;
        unavailable.add(next);
        continue;
      } finally {
        if (change === request) gallery.classList.remove('is-loading');
      }
      if (change !== request) return;

      images[current].classList.remove('on');
      images[current].setAttribute('aria-hidden', 'true');
      current = next;
      images[current].classList.add('on');
      images[current].removeAttribute('aria-hidden');
      count.textContent = String(current + 1).padStart(2, '0') + ' / ' + String(images.length).padStart(2, '0');
      if (caption) caption.textContent = image.alt;
      preload(current, direction);
      return;
    }
  };

  gallery.querySelector('.gprev').addEventListener('click', () => move(-1));
  gallery.querySelector('.gnext').addEventListener('click', () => move(1));
  gallery.addEventListener('keydown', event => {
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    event.preventDefault();
    move(event.key === 'ArrowLeft' ? -1 : 1);
  });
  view.addEventListener('touchstart', event => {
    touchStart = event.touches.length === 1 ? event.touches[0] : null;
  }, { passive: true });
  view.addEventListener('touchend', event => {
    if (!touchStart) return;
    const touch = event.changedTouches[0];
    const dx = touch.clientX - touchStart.clientX;
    const dy = touch.clientY - touchStart.clientY;
    touchStart = null;
    if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) move(dx < 0 ? 1 : -1);
  }, { passive: true });
  view.addEventListener('touchcancel', () => { touchStart = null; });
  gallery.classList.add('is-ready');
  const warm = () => preload(0, 1);
  if (images[0].complete) warm();
  else images[0].addEventListener('load', warm, { once: true });
  const recoverFirstImage = () => {
    unavailable.add(0);
    if (current === 0 && target === 0) move(1);
  };
  if (images[0].complete && !images[0].naturalWidth) recoverFirstImage();
  else images[0].addEventListener('error', recoverFirstImage, { once: true });
});

// menu do celular
const hdr = document.querySelector('.top');
const burger = document.querySelector('.burger');
if (hdr && burger) {
  const setMenu = open => {
    hdr.classList.toggle('open', open);
    burger.setAttribute('aria-expanded', String(open));
    burger.setAttribute('aria-label', open ? 'Fechar menu' : 'Abrir menu');
  };
  burger.addEventListener('click', () => setMenu(!hdr.classList.contains('open')));
  hdr.querySelectorAll('.mmenu a').forEach(link => link.addEventListener('click', () => setMenu(false)));
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && hdr.classList.contains('open')) {
      setMenu(false);
      burger.focus();
    }
  });
  matchMedia('(max-width: 900px)').addEventListener('change', () => setMenu(false));
}

// A coluna ocupa os primeiros 426 px da marca de 2285 px.
// O recorte termina no espaco entre o simbolo e o lettering.
const headerBrand = hdr?.querySelector('.logo');
if (headerBrand) {
  const artwork = headerBrand.querySelector('img');
  let assembly;
  const assemble = () => {
    if (!artwork.animate || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    assembly?.cancel();
    const contour = level =>
      'polygon(0 ' + level + '%,22% ' + level + '%,22% 0,100% 0,100% 100%,0 100%)';
    assembly = artwork.animate([
      {clipPath: contour(100)}, {clipPath: contour(0)}
    ], {duration: 1600, easing: 'cubic-bezier(.35,0,.2,1)'});
  };
  assemble();
  headerBrand.addEventListener('pointerenter', event => {
    if (event.pointerType === 'mouse') assemble();
  });
  headerBrand.addEventListener('focus', () => { if (headerBrand.matches(':focus-visible')) assemble(); });
}

// abas de servicos (a ancora da URL abre a aba certa)
const tabs = [...document.querySelectorAll('.tabs a')];
if (tabs.length) {
  const panels = [...document.querySelectorAll('.panel')];
  const show = (slug, scroll) => {
    if (!panels.some(p => p.id === slug)) slug = panels[0].id;
    tabs.forEach(t => t.classList.toggle('on', t.dataset.tab === slug));
    panels.forEach(p => p.classList.toggle('on', p.id === slug));
    if (scroll) document.querySelector('.tabs').scrollIntoView({ behavior: 'smooth', block: 'start' });
  };
  tabs.forEach(t => t.addEventListener('click', e => {
    e.preventDefault();
    history.replaceState(null, '', '#' + t.dataset.tab);
    show(t.dataset.tab, false);
  }));
  const initial = location.hash.slice(1);
  show(initial, !!initial);
  addEventListener('hashchange', () => show(location.hash.slice(1), true));
}

// Com um endpoint configurado, o formulário confirma que o servidor aceitou o envio.
document.querySelectorAll('.cform').forEach(f => f.addEventListener('submit', async e => {
  e.preventDefault();
  const action = f.getAttribute('action');
  const data = new FormData(f);
  if (action.startsWith('mailto:')) {
    const body = [...data.entries()].filter(([, v]) => v).map(([k, v]) => `${k}: ${v}`).join('\n');
    location.href = `${action}?subject=${encodeURIComponent('Contato pelo site')}&body=${encodeURIComponent(body)}`;
    return;
  }

  const submit = f.querySelector('button[type=submit]');
  const status = f.querySelector('.form-status');
  if (submit.disabled) return;
  submit.disabled = true;
  status.textContent = 'Enviando mensagem…';
  try {
    const response = await fetch(action, { method: 'POST', headers: { Accept: 'application/json' }, body: data });
    const contentType = response.headers.get('content-type') || '';
    const accepted = response.status === 204 || (response.ok && contentType.includes('application/json') && (await response.json()).ok === true);
    if (!accepted) throw new Error('O servidor não confirmou o envio.');
    f.reset();
    status.textContent = 'Mensagem enviada.';
  } catch {
    status.textContent = 'O envio falhou. Tente novamente ou fale pelo WhatsApp.';
  } finally {
    submit.disabled = false;
  }
}));

// Apenas o título muda a cada 10 s. O vídeo tem reprodução independente.
const hero = document.querySelector('.hero2');
if (hero) {
  const slides = [...hero.querySelectorAll('.slide')];
  const dots = [...hero.querySelectorAll('.bar-i')];
  const video = hero.querySelector('.hero-video');
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)');
  let i = 0, timer;
  const go = n => {
    const next = (n + slides.length) % slides.length;
    slides[i].classList.remove('on');
    slides[i].setAttribute('aria-hidden', 'true');
    dots[i].classList.remove('on');
    dots[i].setAttribute('aria-pressed', 'false');
    i = next;
    void slides[i].offsetWidth;
    slides[i].classList.add('on');
    slides[i].setAttribute('aria-hidden', 'false');
    dots[i].classList.add('on');
    dots[i].setAttribute('aria-pressed', 'true');
    schedule();
  };
  const schedule = () => {
    clearTimeout(timer);
    if (!reduceMotion.matches) timer = setTimeout(() => go(i + 1), 10000);
  };
  dots.forEach(d => d.addEventListener('click', () => go(+d.dataset.i)));
  // arrastar para o lado no celular
  let x0 = null;
  hero.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true });
  hero.addEventListener('touchend', e => {
    if (x0 === null) return;
    const dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 50) go(i + (dx < 0 ? 1 : -1));
    x0 = null;
  });
  const applyMotionPreference = () => {
    video.autoplay = !reduceMotion.matches;
    if (reduceMotion.matches) video.pause();
    else video.play().catch(() => {});
    schedule();
  };
  reduceMotion.addEventListener('change', applyMotionPreference);
  applyMotionPreference();
}

// titulos de secao: palavras sobem uma a uma
document.querySelectorAll('.shead h2, .stext h2, .cbody h2, .ptxt h2, .finfo h1, .phero h1').forEach(h => {
  let n = 0;
  const wrap = (txt, bold) => txt.split(/(\s+)/).map(w => /^\s+$/.test(w) || !w ? w :
    `<span class="w"><span style="transition-delay:${(n++) * 70}ms">${bold ? '<b>' + w + '</b>' : w}</span></span>`).join('');
  h.innerHTML = [...h.childNodes].map(c => c.nodeType === 3 ? wrap(c.textContent, false) : wrap(c.textContent, true)).join('');
  h.classList.add('words');
});

// animacoes ao rolar: secoes e cards entram em sequencia
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const groups = ['.shead', '.ncards', '.tiles5', '.stiles', '.ogrid', '.stext', '.cbody', '.cer', '.finfo', '.tabs'];
const items = [];
groups.forEach(sel => document.querySelectorAll(sel).forEach(g => {
  const kids = g.matches('.ncards,.tiles5,.stiles,.ogrid,.cer') ? [...g.children] : [...g.children];
  kids.forEach((k, n) => { k.classList.add('rv'); k.style.transitionDelay = Math.min(n, 6) * 90 + 'ms'; items.push(k); });
}));
document.querySelectorAll('.sphoto, .cphoto, .pimg').forEach(el => { el.classList.add('rv-img'); items.push(el); });
document.querySelectorAll('.loop').forEach(el => { el.classList.add('rv'); items.push(el); });
document.querySelectorAll('.logos').forEach(g => [...g.children].forEach((k, n) => { k.classList.add('rv'); k.style.transitionDelay = (n % 6) * 70 + 'ms'; items.push(k); }));
document.querySelectorAll('.words').forEach(h => items.push(h));
document.querySelectorAll('.tile, .stile, .ophoto').forEach(el => { el.classList.add('zoom-in'); items.push(el); });

// contador dos numeros (so na faixa da home)
const countUp = el => {
  const node = el.firstChild;
  if (!node || node.nodeType !== 3) return;
  const raw = node.textContent.trim();
  const target = parseInt(raw.replace(/\D/g, ''), 10);
  if (!target || calm) return;
  const plus = raw.startsWith('+') ? '+' : '';
  // contagem curta e suave: so os ultimos 8% do valor
  const from = 0, t0 = performance.now(), dur = 1500;
  const step = t => {
    const p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 4);
    node.textContent = plus + Math.round(from + (target - from) * e).toLocaleString('pt-BR');
    if (p < 1) requestAnimationFrame(step);
  };
  node.textContent = plus + from.toLocaleString('pt-BR');
  requestAnimationFrame(step);
};

if ('IntersectionObserver' in window && !calm) {
  const io = new IntersectionObserver(entries => entries.forEach(e => {
    if (!e.isIntersecting) return;
    e.target.classList.add('in');
    if (e.target.closest('#numeros') && e.target.classList.contains('nc')) countUp(e.target.querySelector('b'));
    io.unobserve(e.target);
  }), { threshold: .15, rootMargin: '0px 0px -40px 0px' });
  items.forEach(el => io.observe(el));
} else items.forEach(el => el.classList.add('in'));

// leve movimento das fotos grandes ao rolar
const par = [...document.querySelectorAll('.sphoto img, .cphoto img')];
if (par.length && !calm) {
  let ticking = false;
  const move = () => {
    par.forEach(img => {
      const r = img.parentElement.getBoundingClientRect();
      const off = Math.max(-28, Math.min(28, (r.top + r.height / 2 - innerHeight / 2) * -0.06));
      img.style.transform = `scale(1.12) translateY(${off.toFixed(1)}px)`;
    });
    ticking = false;
  };
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(move); } }, { passive: true });
  move();
}

// cabecalho compacta ao rolar
const hdrEl = document.querySelector('.top');
const onScrollHdr = () => hdrEl && hdrEl.classList.toggle('compact', scrollY > 40);
addEventListener('scroll', onScrollHdr, { passive: true }); onScrollHdr();
// paginas internas: titulo do topo aparece logo
document.querySelectorAll('.phero .words, .finfo .words').forEach(h => setTimeout(() => h.classList.add('in'), 150));

// fallback final: se o observador de rolagem nao disparar em 6 s, revela o que ja passou na tela
setTimeout(() => {
  document.querySelectorAll('.rv,.rv-img,.words,.zoom-in').forEach(e => {
    if (e.getBoundingClientRect().top < innerHeight) e.classList.add('in');
  });
}, 6000);

// proposta 2: anima o grafismo da coluna quando a secao Empresa aparece
const emp = document.getElementById('empresa');
if (emp && 'IntersectionObserver' in window) {
  const io2 = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { emp.classList.add('seen'); io2.disconnect(); } }), { threshold: .25 });
  io2.observe(emp);
} else if (emp) emp.classList.add('seen');

document.querySelectorAll('.nc').forEach((card) => {
  card.addEventListener('pointermove', (event) => {
    const rect = card.getBoundingClientRect();
    card.style.setProperty('--mx', `${event.clientX - rect.left}px`);
    card.style.setProperty('--my', `${event.clientY - rect.top}px`);
  });
  card.addEventListener('pointerleave', () => {
    card.style.removeProperty('--mx');
    card.style.removeProperty('--my');
  });
});
// A textura acompanha o ponteiro dentro do painel de setores.
const sectorPanel = document.querySelector('.sector-copy');
if (sectorPanel && matchMedia('(hover: hover) and (pointer: fine)').matches) {
  const section = sectorPanel.closest('.sectors');
  sectorPanel.addEventListener('pointermove', event => {
    const bounds = sectorPanel.getBoundingClientRect();
    const x = (event.clientX - bounds.left) / bounds.width - .5;
    const y = (event.clientY - bounds.top) / bounds.height - .5;
    section.style.setProperty('--map-x', (x * 24).toFixed(1) + 'px');
    section.style.setProperty('--map-y', (y * 24).toFixed(1) + 'px');
  });
  sectorPanel.addEventListener('pointerleave', () => {
    section.style.removeProperty('--map-x');
    section.style.removeProperty('--map-y');
  });
}

// Navegação dos carrosséis de cards no celular e tablet.
document.querySelectorAll('.tiles5, .ogrid').forEach((track, groupIndex) => {
  const cards = Array.from(track.children);
  if (cards.length < 2) return;

  const controls = document.createElement('div');
  controls.className = 'card-pagination';
  controls.setAttribute('role', 'group');
  controls.setAttribute('aria-label', track.matches('.tiles5') ? 'Escolher serviço' : 'Escolher obra');
  track.id ||= 'card-track-' + groupIndex;
  track.after(controls);

  function positions() {
    const left = track.getBoundingClientRect().left;
    const inset = parseFloat(getComputedStyle(track).scrollPaddingLeft) || 0;
    const limit = track.scrollWidth - track.clientWidth;
    return cards.map(card => Math.max(0, Math.min(limit,
      card.getBoundingClientRect().left - left + track.scrollLeft - inset)));
  }

  const buttons = cards.map((card, i) => {
    const button = document.createElement('button');
    button.type = 'button';
    button.setAttribute('aria-controls', track.id);
    button.setAttribute('aria-label', (i + 1) + ' de ' + cards.length + ': ' + card.querySelector('h3').textContent);
    button.addEventListener('click', () => {
      track.scrollTo({ left: positions()[i],
        behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth' });
    });
    controls.append(button);
    return button;
  });

  function update() {
    const scrollable = track.scrollWidth > track.clientWidth + 1;
    controls.hidden = !scrollable;
    if (!scrollable) {
      cards.forEach(card => card.classList.remove('is-current'));
      return;
    }
    const stops = positions();
    const current = stops.reduce((best, stop, i) =>
      Math.abs(stop - track.scrollLeft) < Math.abs(stops[best] - track.scrollLeft) ? i : best, 0);
    buttons.forEach((button, i) => {
      cards[i].classList.toggle('is-current', i === current);
      if (i === current) button.setAttribute('aria-current', 'true');
      else button.removeAttribute('aria-current');
    });
  }

  track.addEventListener('scroll', update, { passive: true });
  if ('ResizeObserver' in window) new ResizeObserver(update).observe(track);
  else window.addEventListener('resize', update);
  update();
});

// Cada desenho toca uma vez ao entrar na tela e pode ser repetido.
const sectorCards = document.querySelectorAll('.sector-chip');
const reducedSectorMotion = matchMedia('(prefers-reduced-motion: reduce)');
function drawSector(card) {
  if (reducedSectorMotion.matches) return;
  card.classList.remove('is-drawing');
  void card.offsetWidth;
  card.classList.add('is-drawing');
}
const sectorEntrance = 'IntersectionObserver' in window
  ? new IntersectionObserver(entries => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        drawSector(entry.target);
        sectorEntrance.unobserve(entry.target);
      }
    }, { threshold: .6 })
  : null;

sectorCards.forEach(card => {
  sectorEntrance?.observe(card);
  card.addEventListener('pointerenter', event => {
    if (event.pointerType !== 'touch') drawSector(card);
  });
  card.addEventListener('pointerup', event => {
    if (event.pointerType === 'touch') drawSector(card);
  });
});
