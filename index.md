---
title: Ariadne Threadkit
description: A notepad for technical work that finds the fix you already wrote. Your notes stay on your computer, on Windows and Linux.
layout: default
thread_spine: true
---

<!-- Station 0: Working note hero (from B) + F headline & fact strip -->
<section class="station" aria-labelledby="hero-heading">
  <div class="workbench-head">
    <h1 id="hero-heading">A notepad that finds the fix you already wrote.</h1>
    <p class="workbench-lead">
      Pick one of three lines from the real demo notes to see what Ariadne brings back or keeps hidden.
    </p>
  </div>

  <div class="meta-strip" aria-label="At a glance">
    <div class="meta-cell">
      <strong>Platforms</strong>
      <span>Windows &amp; Linux (.deb)</span>
    </div>
    <div class="meta-cell">
      <strong>Storage</strong>
      <span>On your own computer</span>
    </div>
    <div class="meta-cell">
      <strong>Account</strong>
      <span>None, no tracking</span>
    </div>
    <div class="meta-cell">
      <strong>Latest file</strong>
      <span class="mono" id="meta-version">v0.23.2</span>
    </div>
  </div>

  <div class="desk">
    <div class="note-pane">
      <div class="pane-meta">
        <span id="active-tab">Shop is down on web-03</span>
        <span>Local note</span>
      </div>

      <div class="scenario-picker" role="group" aria-label="Choose an example note line">
        <button type="button" class="scenario-btn" data-case="error" aria-pressed="true">
          <span class="scenario-dot" aria-hidden="true"></span>
          <span class="mono">Error: connect ECONNREFUSED 10.20.0.31:5432</span>
          <span class="scenario-tag">Seen before</span>
        </button>
        <button type="button" class="scenario-btn" data-case="ask" aria-pressed="false">
          <span class="scenario-dot" aria-hidden="true"></span>
          <span class="mono">how much was the December bill</span>
          <span class="scenario-tag">Ask</span>
        </button>
        <button type="button" class="scenario-btn" data-case="secret" aria-pressed="false">
          <span class="scenario-dot" aria-hidden="true"></span>
          <span class="mono">NAS_PASSWORD=…</span>
          <span class="scenario-tag">Secret</span>
        </button>
      </div>

      <div class="note-editor-preview">
        <div class="note-title" id="note-title">Shop is down on web-03</div>
        <div class="note-line" id="note-line">
          <span class="mono">Error: connect ECONNREFUSED 10.20.0.31:5432</span>
          <span class="kind">Error</span>
        </div>
        <div class="note-prose" id="note-prose">Ariadne recognises the error as you type and checks your older notes on this computer.</div>
      </div>
    </div>

    <div class="recall-pane" aria-live="polite">
      <div class="recall-content" id="recall-content">
        <div class="recall-heading" id="recall-heading">Seen before in 1 note</div>
        <div class="thread-bridge" id="thread-bridge" aria-hidden="true"></div>
        <div class="recall-source" id="recall-source">“Orders API down after the Tuesday update”</div>
        <div class="recall-detail" id="recall-detail">
          <div class="recall-row">
            <strong>Last fix</strong>
            <span class="mono">fixed: postgresql wasn’t set to start after a reboot</span>
          </div>
          <div class="recall-row">
            <strong>Didn’t work</strong>
            <span class="mono">restarting nginx didn’t work</span>
          </div>
          <div class="recall-row">
            <strong>Command run</strong>
            <span class="mono">sudo systemctl enable --now postgresql</span>
          </div>
        </div>
      </div>

      <div class="recall-actions">
        <span id="recall-meta">Opens the old note at the exact line.</span>
        <button type="button" class="peek-btn" id="peek-btn" hidden>Reveal password</button>
      </div>
    </div>
  </div>

  <p class="demo-caption">A small demo, not the full app. Runs only in this page.</p>

  <div class="below-workbench-bar">
    <div class="hero-actions">
      <a class="btn" href="#download">Download for Windows or Linux</a>
      <a href="{{ '/demo/' | relative_url }}">See it work</a>
    </div>
    <span class="meta">Free and open source. Notes stay on your computer. No account.</span>
  </div>
</section>

<!-- Station 01: Real app proof -->
<section id="how-it-works" class="station" aria-labelledby="how-heading">
  <span class="station-tick" aria-hidden="true"></span>
  <span class="station-label">01 · Real app proof</span>
  <div class="station-head">
    <h2 id="how-heading">That was a sketch. Here’s the real app.</h2>
    <p>Every clip and picture below comes straight from Ariadne Threadkit with made-up notes. The clips have no sound and only play when you press play. <a href="{{ '/demo/' | relative_url }}">See all clips and pictures</a>.</p>
  </div>

  <div class="proof-grid">
    <figure class="proof-item">
      <div class="clip-mat">
        <video class="clip-frame" controls muted playsinline preload="none" width="2240" height="1400" poster="{{ '/media/demo-1_error-and-its-old-fix_light.webp' | relative_url }}" src="{{ '/media/demo-1_error-and-its-old-fix_light.mp4' | relative_url }}" aria-label="Clip: an error is typed into a new note, the old fix appears above it, and one click opens that note"></video>
      </div>
      <h3>An error returns, and so does your fix</h3>
      <p>Shows what worked, what didn’t, and opens the old note at that exact line.</p>
    </figure>

    <figure class="proof-item">
      <div class="clip-mat">
        <video class="clip-frame" controls muted playsinline preload="none" width="2240" height="1400" poster="{{ '/media/demo-2_ask-your-notes_light.webp' | relative_url }}" src="{{ '/media/demo-2_ask-your-notes_light.mp4' | relative_url }}" aria-label="Clip: the question how much was the December bill is typed, the line with the amount is found, and one click opens it"></video>
      </div>
      <h3>Ask your notes in plain words</h3>
      <p>Answers with a line from your note. If it isn’t there, it says so. Works offline once its optional model is downloaded.</p>
    </figure>
  </div>
</section>

<!-- Station 02: Privacy & everyday work -->
<section id="privacy" class="station" aria-labelledby="privacy-heading">
  <span class="station-tick" aria-hidden="true"></span>
  <span class="station-label">02 · Privacy &amp; everyday work</span>
  <div class="station-head">
    <h2 id="privacy-heading">Quiet about your notes</h2>
    <p>Notes stay on your computer, with no account, no tracking and no advertising. Encrypt them with no daily password, or add a passcode if you want one. Read the <a href="{{ '/privacy/' | relative_url }}">privacy policy</a>.</p>
  </div>

  <div class="privacy-rows">
    <ul class="fact-table">
      <li>
        <strong>Secrets stay blurred</strong>
        <span>Passwords and keys it recognises are blurred until you point at them, and left out when you save a note as a file unless you choose to keep them.</span>
      </li>
      <li>
        <strong>Going online</strong>
        <span>Only when you use Google Drive, OneDrive or Dropbox, when you download a model, and once a day to ask GitHub for the newest version, which can be turned off.</span>
      </li>
      <li>
        <strong>Share with AI tools</strong>
        <span>Off unless you switch it on. It can let another program on your computer read your notes.</span>
      </li>
      <li>
        <strong>The rest of the notepad</strong>
        <span>Two notes side by side, tasks, projects, templates, code blocks, and light and dark themes.</span>
      </li>
    </ul>

    <figure>
      <div class="shot-mat">
        <div class="shot-crop" style="--x:0.015; --y:0.07; --w:0.97; --h:0.44; --ar:3.53;">
          <img src="{{ '/media/demo-4_two-notes-side-by-side_light.webp' | relative_url }}" width="2240" height="1400" loading="lazy" alt="A server checklist on the left beside notes on the work done on the right.">
        </div>
      </div>
      <figcaption class="shot-caption">Split view: keep a checklist beside the work you’re logging.</figcaption>
    </figure>
  </div>
</section>

<!-- Station 03: Download — terminal dot of the thread -->
<section id="download" class="station" aria-labelledby="download-heading">
  <span class="station-tick" aria-hidden="true"></span>
  <span class="station-label">03 · The thread ends here</span>
  <div class="station-head">
    <h2 id="download-heading">Download Ariadne Threadkit</h2>
    <p>A private notepad that links your notes for you.<br><span id="release-line">The newest version, for Windows and Linux.</span></p>
  </div>

  <div class="download-grid">
    <div class="dl-block">
      <h3>Windows</h3>
      <p><a class="btn" id="dl-windows" href="https://github.com/abc232648-cloud/ariadne-threadkit/releases/download/v0.23.3/Ariadne-Threadkit_0.23.3_x64-setup.exe">Download for Windows (.exe)</a></p>
      <p class="dl-note">Open the downloaded file. The installer isn’t signed yet, so Windows may show a blue box “Windows protected your PC”. Click <strong>More info</strong>, then <strong>Run anyway</strong>. It installs for your user only and doesn’t need administrator rights.</p>
      <p class="checksum" id="sha-windows"><span class="sha">SHA-256: see the</span> <a href="https://github.com/abc232648-cloud/ariadne-threadkit/releases/latest">releases page</a><span class="sha-end">.</span> Check it in PowerShell: <code>Get-FileHash .\Ariadne-Threadkit_*_x64-setup.exe</code></p>
    </div>

    <div class="dl-block">
      <h3>Linux (Debian, Ubuntu and similar)</h3>
      <p><a class="btn" id="dl-linux" href="https://github.com/abc232648-cloud/ariadne-threadkit/releases/download/v0.23.3/Ariadne-Threadkit_0.23.3_amd64.deb">Download for Linux (.deb)</a></p>
      <p class="dl-note">Then, in a terminal in the download folder, run:</p>
      <pre class="cmd-box"><code id="linux-command">sudo apt install ./Ariadne-Threadkit_*_amd64.deb</code></pre>
      <p class="checksum" id="sha-linux"><span class="sha">SHA-256: see the</span> <a href="https://github.com/abc232648-cloud/ariadne-threadkit/releases/latest">releases page</a><span class="sha-end">.</span> Check it in a terminal: <code>sha256sum Ariadne-Threadkit_*_amd64.deb</code></p>
    </div>
  </div>

  <p class="dl-footnote">
    Windows and Linux only. The app tells you when a new version is out (you can switch this off in Settings). Older versions and checksums are on the <a href="https://github.com/abc232648-cloud/ariadne-threadkit/releases">releases page</a>.
  </p>

  {% include licence-line.html %}

  <script>
  fetch("https://api.github.com/repos/abc232648-cloud/ariadne-threadkit/releases/latest")
    .then((r) => (r.ok ? r.json() : Promise.reject()))
    .then((release) => {
      const find = (end) => (release.assets || []).find((a) => a.name.endsWith(end));
      const size = (a) => ` · ${Math.round(a.size / 1048576)} MB`;
      const sha = (id, a) => {
        const hash = /^sha256:([0-9a-f]{64})$/.exec(a.digest || "");
        if (!hash) return;
        const line = document.getElementById(id);
        line.querySelector(".sha").textContent = "SHA-256 " + hash[1] + " (also on the";
        line.querySelector(".sha-end").textContent = ").";
      };
      const exe = find("_x64-setup.exe"), deb = find("_amd64.deb");
      if (exe) { const b = document.getElementById("dl-windows"); b.href = exe.browser_download_url; b.textContent += size(exe); sha("sha-windows", exe); }
      if (deb) {
        const b = document.getElementById("dl-linux"); b.href = deb.browser_download_url; b.textContent += size(deb); sha("sha-linux", deb);
        document.getElementById("linux-command").textContent = "sudo apt install ./" + deb.name;
      }
      const ver = release.tag_name.replace(/^v/, "");
      document.getElementById("release-line").textContent = `Version ${ver}, for Windows and Linux.`;
      const mv = document.getElementById("meta-version");
      if (mv) mv.textContent = "v" + ver;
    })
    .catch(() => {});
  </script>
</section>

<script>
(function () {
  const cases = {
    error: {
      tab: 'Shop is down on web-03',
      title: 'Shop is down on web-03',
      lineText: 'Error: connect ECONNREFUSED 10.20.0.31:5432',
      kind: 'Error',
      prose: 'Ariadne recognises the error as you type and checks your older notes on this computer.',
      heading: 'Seen before in 1 note',
      source: '“Orders API down after the Tuesday update”',
      rows: [
        ['Last fix', 'fixed: postgresql wasn’t set to start after a reboot'],
        ['Didn’t work', 'restarting nginx didn’t work'],
        ['Command run', 'sudo systemctl enable --now postgresql']
      ],
      meta: 'Opens the old note at the exact line.',
      isSecret: false
    },
    ask: {
      tab: 'Backup server · Ask panel',
      title: 'Ask your notes',
      lineText: 'how much was the December bill',
      kind: 'Plain words',
      prose: 'Read as: December 2026 · amounts. Searched on this computer inside Home lab.',
      heading: '2 lines from 1 note',
      source: '“Electricity readings”',
      rows: [
        ['Amount', 'Paid the December bill: €74.10, from the joint account'],
        ['Line', 'Bill'],
        ['If missing', 'If it isn’t in your notes, Ask says so.']
      ],
      meta: 'Works without the internet once the optional model is downloaded.',
      isSecret: false
    },
    secret: {
      tab: 'Backup server · Secrets: left out',
      title: 'Backup server',
      lineText: 'NAS_PASSWORD=',
      secretValue: 'demo-only-pass-7741',
      kind: 'Secret',
      prose: 'rsync -av --delete /srv/photos/ backup@nas.example.com:/photos/',
      heading: 'Kept out of sight by default',
      source: 'Blurred on screen, left out on save',
      rows: [
        ['On screen', 'Blurred until you point at it or reveal it.'],
        ['When saving as a file', 'Toolbar shows “Secrets: left out” unless you choose to keep them.'],
        ['Made-up value', 'The value shown here is a placeholder for this demo.']
      ],
      meta: 'Point at the blurred text or press Reveal password.',
      isSecret: true
    }
  };

  const buttons = document.querySelectorAll('.scenario-btn');
  const tabEl = document.getElementById('active-tab');
  const titleEl = document.getElementById('note-title');
  const lineEl = document.getElementById('note-line');
  const proseEl = document.getElementById('note-prose');
  const headingEl = document.getElementById('recall-heading');
  const sourceEl = document.getElementById('recall-source');
  const detailEl = document.getElementById('recall-detail');
  const metaEl = document.getElementById('recall-meta');
  const bridgeEl = document.getElementById('thread-bridge');
  const contentEl = document.getElementById('recall-content');
  const peekBtn = document.getElementById('peek-btn');

  let revealed = false;

  function render(key) {
    const c = cases[key];
    if (!c) return;
    revealed = false;
    buttons.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.case === key)));
    tabEl.textContent = c.tab;
    titleEl.textContent = c.title;
    proseEl.textContent = c.prose;
    lineEl.textContent = '';

    const left = document.createElement('span');
    left.className = 'mono';
    left.textContent = c.lineText;
    if (c.isSecret) {
      const s = document.createElement('span');
      s.className = 'secret-blur';
      s.id = 'secret-span';
      s.textContent = c.secretValue;
      left.appendChild(s);
    }
    const kind = document.createElement('span');
    kind.className = 'kind';
    kind.textContent = c.kind;
    lineEl.appendChild(left);
    lineEl.appendChild(kind);

    headingEl.textContent = c.heading;
    sourceEl.textContent = c.source;
    detailEl.textContent = '';
    c.rows.forEach(([label, val]) => {
      const row = document.createElement('div');
      row.className = 'recall-row';
      const st = document.createElement('strong');
      st.textContent = label;
      const sp = document.createElement('span');
      sp.className = key === 'error' ? 'mono' : '';
      sp.textContent = val;
      row.appendChild(st);
      row.appendChild(sp);
      detailEl.appendChild(row);
    });
    metaEl.textContent = c.meta;

    peekBtn.hidden = !c.isSecret;
    peekBtn.textContent = 'Reveal password';

    bridgeEl.classList.remove('animate');
    contentEl.classList.remove('animate');
    void bridgeEl.offsetWidth;
    bridgeEl.classList.add('animate');
    contentEl.classList.add('animate');
  }

  buttons.forEach((btn) => btn.addEventListener('click', () => render(btn.dataset.case)));
  peekBtn.addEventListener('click', () => {
    const s = document.getElementById('secret-span');
    if (!s) return;
    revealed = !revealed;
    s.classList.toggle('revealed', revealed);
    peekBtn.textContent = revealed ? 'Blur password' : 'Reveal password';
  });
})();
</script>
