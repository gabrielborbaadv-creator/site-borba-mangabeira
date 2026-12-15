{
  // Galeria do Instagram (@borbamangabeiradvocacia) — posts vindos do feed JSON do Behold, mostrados de 6 em 6.
  const FEED = 'https://feeds.behold.so/GdWColdAomzQwfDbmlOD';
  const PROF = 'https://www.instagram.com/borbamangabeiradvocacia/';
  const feed = document.getElementById('igFeed');
  if (feed) {
    const pos = document.getElementById('igPos'), prv = document.getElementById('igPrev'), nxt = document.getElementById('igNext');
    const ctrl = pos.parentElement, note = feed.parentElement.querySelector('.note');
    const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
    const safeUrl = u => /^https:\/\//.test(String(u || '')) ? u : '';
    let pages = [];

    const render = posts => {
      pages = [];
      for (let i = 0; i < posts.length; i += 6) pages.push(posts.slice(i, i + 6));
      feed.innerHTML = pages.map(pg => '<div class="pg">' + pg.map(p => {
        const url = safeUrl(p.url) || PROF, img = safeUrl(p.img);
        const label = p.alt ? `Post do Instagram: ${p.alt}` : 'Ver post no Instagram';
        return `<a href="${esc(url)}" target="_blank" rel="noopener" aria-label="${esc(label)}">${img ? `<img class="real" src="${esc(img)}" alt="" loading="lazy">` : '<img src="simbolo.webp" alt="">'}</a>`;
      }).join('') + '</div>').join('');
      ctrl.style.display = pages.length > 1 ? '' : 'none';
      feed.scrollLeft = 0;
      upd();
    };

    const cur = () => Math.round(feed.scrollLeft / (feed.clientWidth || 1));
    const upd = () => { if (!pages.length) return; const c = cur(); pos.textContent = `${c + 1} de ${pages.length}`; prv.disabled = c <= 0; nxt.disabled = c >= pages.length - 1; };
    const go = d => { const c = Math.min(pages.length - 1, Math.max(0, cur() + d)); feed.scrollTo({left: c * feed.clientWidth, behavior: 'smooth'}); };
    prv.addEventListener('click', () => go(-1));
    nxt.addEventListener('click', () => go(1));
    feed.addEventListener('keydown', e => { if (e.key === 'ArrowRight') { e.preventDefault(); go(1); } if (e.key === 'ArrowLeft') { e.preventDefault(); go(-1); } });
    feed.addEventListener('scroll', () => requestAnimationFrame(upd), {passive: true});

    // Enquanto carrega (ou se o feed não responder): quadros com o símbolo, levando ao perfil
    render(Array.from({length: 6}, () => ({url: PROF})));

    fetch(FEED).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); }).then(data => {
      const list = Array.isArray(data) ? data : (data.posts || []);
      const posts = list.map(p => ({
        url: p.permalink,
        img: (p.sizes && (p.sizes.medium?.mediaUrl || p.sizes.small?.mediaUrl || p.sizes.large?.mediaUrl)) || p.thumbnailUrl || (p.mediaType !== 'VIDEO' ? p.mediaUrl : ''),
        alt: String(p.prunedCaption || p.caption || '').slice(0, 120)
      })).filter(p => p.img);
      if (posts.length) { render(posts); if (note) note.hidden = true; }
    }).catch(() => {});
  }
}
{
  // Carrossel de avaliações (aparece quando há mais de uma)
  const t = document.getElementById('rvTrack'), p = document.getElementById('rvPrev'), n = document.getElementById('rvNext');
  if (t && p && n) {
    const step = () => (t.firstElementChild ? t.firstElementChild.getBoundingClientRect().width + 20 : t.clientWidth);
    const upd = () => { p.disabled = t.scrollLeft <= 2; n.disabled = t.scrollLeft + t.clientWidth >= t.scrollWidth - 2; };
    p.addEventListener('click', () => t.scrollBy({left: -step(), behavior: 'smooth'}));
    n.addEventListener('click', () => t.scrollBy({left: step(), behavior: 'smooth'}));
    t.addEventListener('keydown', e => { if (e.key === 'ArrowRight') { e.preventDefault(); n.click(); } if (e.key === 'ArrowLeft') { e.preventDefault(); p.click(); } });
    t.addEventListener('scroll', () => requestAnimationFrame(upd), {passive: true});
    upd();
  }
}
