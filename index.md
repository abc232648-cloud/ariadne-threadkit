---
title: Ariadne Threadkit
---

# Ariadne Threadkit

Write it. Find it.

A notepad for technical work: developers, system administrators, DevOps,
students and security people. Your notes stay on your computer, in Windows or Linux.

- It recognises commands, errors, logs, code and secrets as you type.
- **Memory** remembers the commands, errors and fixes in your notes, so you can
  find that fix again.
- A workspace can be locked with a passcode and is then encrypted on your computer.
- There is no account, no tracking and no advertising.

## Download

<p id="release-line">The newest version, for Windows and Linux.</p>

### Windows

<p><a class="download-button" id="dl-windows" href="https://github.com/abc232648-cloud/ariadne-threadkit/releases/download/v0.21.0/Ariadne-Threadkit_0.21.0_x64-setup.exe">Download for Windows (.exe)</a></p>
<p class="checksum" id="sha-windows"><span class="sha">SHA-256: see the</span> <a href="https://github.com/abc232648-cloud/ariadne-threadkit/releases/latest">releases page</a><span class="sha-end">.</span> Check it in PowerShell: <code>Get-FileHash .\Ariadne-Threadkit_*_x64-setup.exe</code></p>

Open the downloaded file. The installer isn't signed yet, so Windows may show a
blue box "Windows protected your PC". Click **More info**, then **Run anyway**.
It installs for your user only and doesn't need administrator rights.

### Linux (Debian, Ubuntu and similar)

<p><a class="download-button" id="dl-linux" href="https://github.com/abc232648-cloud/ariadne-threadkit/releases/download/v0.21.0/Ariadne-Threadkit_0.21.0_amd64.deb">Download for Linux (.deb)</a></p>
<p class="checksum" id="sha-linux"><span class="sha">SHA-256: see the</span> <a href="https://github.com/abc232648-cloud/ariadne-threadkit/releases/latest">releases page</a><span class="sha-end">.</span> Check it in a terminal: <code>sha256sum Ariadne-Threadkit_*_amd64.deb</code></p>

Then, in a terminal in the download folder, run:

<pre><code id="linux-command">sudo apt install ./Ariadne-Threadkit_*_amd64.deb</code></pre>

The app tells you when a new version is out (you can switch this off in Settings).
Older versions and checksums are on the
[releases page](https://github.com/abc232648-cloud/ariadne-threadkit/releases).

<script>
// Shows the newest release's size and SHA-256 on the page. The button links
// themselves are kept current by .github/workflows/update-download-links.yml,
// so a click downloads the file even if GitHub doesn't answer here.
fetch("https://api.github.com/repos/abc232648-cloud/ariadne-threadkit/releases/latest")
  .then((r) => (r.ok ? r.json() : Promise.reject()))
  .then((release) => {
    const find = (end) => (release.assets || []).find((a) => a.name.endsWith(end));
    const size = (a) => ` · ${Math.round(a.size / 1048576)} MB`;
    // GitHub's own SHA-256 of the file, to compare with the downloaded one.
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
    document.getElementById("release-line").textContent = `Version ${release.tag_name.replace(/^v/, "")}, for Windows and Linux.`;
  })
  .catch(() => {});
</script>

## Policies

- [Privacy policy](privacy.md)
- [Terms of service](terms.md)

## Contact
1punkyape@gmail.com

Questions about the app or these policies: open an issue at
[github.com/abc232648-cloud/ariadne-threadkit/issues](https://github.com/abc232648-cloud/ariadne-threadkit/issues).
