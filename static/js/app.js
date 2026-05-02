/* LinguaFlow — Client JS */
document.addEventListener('DOMContentLoaded', () => {
    // ── Navigation ────────────────────────────────────────────────────
    const navLinks = document.querySelectorAll('.nav-link');
    const sections = document.querySelectorAll('.section');

    navLinks.forEach(link => {
        link.addEventListener('click', e => {
            e.preventDefault();
            const target = link.dataset.section;
            navLinks.forEach(l => l.classList.remove('active'));
            link.classList.add('active');
            sections.forEach(s => s.classList.toggle('active', s.id === target));
        });
    });

    // ── Swap Languages ────────────────────────────────────────────────
    const swapBtn = document.getElementById('swap-lang');
    if (swapBtn) {
        swapBtn.addEventListener('click', () => {
            const src = document.getElementById('src-lang');
            const tgt = document.getElementById('tgt-lang');
            if (src.value === 'en') return; // keep EN as source
            const tmp = src.value;
            src.value = tgt.value;
            tgt.value = tmp;
        });
    }

    // ── AI Translate Button ───────────────────────────────────────────
    const translateBtn = document.getElementById('btn-translate');
    if (translateBtn) {
        translateBtn.addEventListener('click', async () => {
            const srcLang = document.getElementById('src-lang').value;
            const tgtLang = document.getElementById('tgt-lang').value;
            const pendingSegs = document.querySelectorAll('.pane-target .seg-pending .seg-text.seg-empty');

            for (const seg of pendingSegs) {
                seg.style.opacity = '0.5';
                try {
                    const res = await fetch('/api/translate', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ source: seg.closest('.segment').dataset.id, target: tgtLang })
                    });
                    const data = await res.json();
                    seg.textContent = data.translation;
                    seg.classList.remove('seg-empty');
                    seg.closest('.segment').classList.remove('seg-pending');
                    seg.closest('.segment').classList.add('seg-translated');
                    const badge = seg.closest('.segment').querySelector('.seg-status-badge');
                    if (badge) {
                        badge.textContent = 'translated';
                        badge.className = 'seg-status-badge badge-translated';
                    }
                } catch (err) {
                    seg.textContent = '[Translation error]';
                }
                seg.style.opacity = '1';
            }
        });
    }

    // ── TM Search ─────────────────────────────────────────────────────
    const tmSearchInput = document.getElementById('tm-search-input');
    if (tmSearchInput) {
        tmSearchInput.addEventListener('keyup', async (e) => {
            const query = e.target.value.trim();
            if (query.length < 2) return;
            try {
                const res = await fetch('/api/tm-search', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ query })
                });
                const data = await res.json();
                console.log('TM results:', data);
            } catch (err) {
                console.error('TM search error:', err);
            }
        });
    }

    // ── Segment click highlight ───────────────────────────────────────
    document.querySelectorAll('.pane-source .segment').forEach(seg => {
        seg.addEventListener('click', () => {
            document.querySelectorAll('.segment').forEach(s => s.style.background = '');
            seg.style.background = 'rgba(16,185,129,0.08)';
            const id = seg.dataset.id;
            const target = document.querySelector(`.pane-target .segment[data-id="${id}"]`);
            if (target) target.style.background = 'rgba(16,185,129,0.08)';
        });
    });

    // ── Animate progress bars on load ─────────────────────────────────
    setTimeout(() => {
        document.querySelectorAll('.progress-fill').forEach(bar => {
            const w = bar.style.width;
            bar.style.width = '0';
            requestAnimationFrame(() => { bar.style.width = w; });
        });
    }, 100);
});
