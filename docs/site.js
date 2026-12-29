const examples = ['commands', 'build-app'].map(id => {
  const block = document.getElementById(id);
  const win = block.textContent;
  const linux = win.replace('python -m venv', 'python3 -m venv')
    .replaceAll('.\\.venv\\Scripts\\python.exe', '.venv/bin/python');
  return { block, win, linux };
});
function choose(os) {
  document.querySelectorAll('[data-os]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.os === os)));
  document.querySelectorAll('#shell, #app-shell').forEach(label => {
    label.textContent = os === 'win' ? 'PowerShell' : 'Linux shell';
  });
  examples.forEach(example => { example.block.textContent = example[os]; });
}
document.querySelectorAll('[data-os]').forEach(b => b.addEventListener('click', () => choose(b.dataset.os)));
if (/Linux/i.test(navigator.platform)) choose('linux');
document.querySelectorAll('[data-copy]').forEach(button => {
  button.setAttribute('aria-live', 'polite');
  button.addEventListener('click', async () => {
    const source = document.getElementById(button.dataset.copy);
    try {
      await navigator.clipboard.writeText(source.textContent);
      button.textContent = 'Copied';
    } catch {
      const range = document.createRange();
      range.selectNodeContents(source);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      button.textContent = 'Selected';
    }
    setTimeout(() => {button.textContent = 'Copy';}, 1800);
  });
});
