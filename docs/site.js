const block = document.querySelector('#commands');
const windows = block.textContent;
const linux = windows.replace('python -m venv', 'python3 -m venv')
  .replaceAll('.\\.venv\\Scripts\\python.exe', '.venv/bin/python');
function choose(os) {
  document.querySelectorAll('[data-os]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.os === os)));
  document.querySelector('#shell').textContent = os === 'win' ? 'PowerShell' : 'Linux shell';
  block.textContent = os === 'win' ? windows : linux;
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
