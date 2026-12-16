const install = document.getElementById('install');
const picker = install.querySelector('.picker');
const panels = Array.from(install.querySelectorAll('.app-panel'));
const tabs = panels.map((panel, index) => {
  const title = panel.querySelector('h3');
  const tab = document.createElement('button');
  tab.type = 'button';
  tab.id = 'tab-' + panel.id;
  tab.setAttribute('role', 'tab');
  tab.setAttribute('aria-controls', panel.id);
  tab.append(...title.childNodes);
  title.remove();
  panel.setAttribute('role', 'tabpanel');
  panel.setAttribute('aria-labelledby', tab.id);
  panel.tabIndex = 0;
  picker.append(tab);
  tab.addEventListener('click', () => selectApp(index, true));
  tab.addEventListener('keydown', event => {
    const next = {
      ArrowRight: (index + 1) % panels.length,
      ArrowLeft: (index + panels.length - 1) % panels.length,
      Home: 0,
      End: panels.length - 1
    }[event.key];
    if (next === undefined) return;
    event.preventDefault();
    selectApp(next, true);
    tabs[next].focus();
  });
  return tab;
});
picker.setAttribute('role', 'tablist');
picker.hidden = false;

function selectApp(index, updateURL) {
  panels.forEach((panel, i) => {
    const selected = index === i;
    panel.hidden = !selected;
    tabs[i].setAttribute('aria-selected', String(selected));
    tabs[i].tabIndex = selected ? 0 : -1;
  });
  if (updateURL) history.replaceState(null, '', '#' + panels[index].id);
}

function followAppLink() {
  const index = panels.findIndex(panel => '#' + panel.id === location.hash);
  if (index < 0) return;
  selectApp(index, false);
  install.scrollIntoView({block: 'start'});
  tabs[index].focus({preventScroll: true});
}
selectApp(0, false);
window.addEventListener('hashchange', followAppLink);
window.addEventListener('load', followAppLink);

// Expose the exact value for manual copying when clipboard access is blocked.
function offerManualCopy(button, value, message) {
  let input = message.querySelector('input');
  if (!input) {
    input = document.createElement('input');
    input.type = 'text';
    input.readOnly = true;
    input.setAttribute('aria-label', button.getAttribute('aria-label') || 'Text to copy');
    message.replaceChildren('Select and copy manually', input);
  }
  input.value = value;
  input.focus();
  input.select();
}

const sprite = '/research/icons/ui.svg#';
function wireCopy(button, readValue) {
  const status = button.nextElementSibling;
  const icon = button.querySelector('use');
  let timer;
  button.hidden = false;
  button.addEventListener('click', async () => {
    const value = readValue();
    clearTimeout(timer);
    try {
      await navigator.clipboard.writeText(value);
      icon.setAttribute('href', sprite + 'done');
      button.classList.add('copied');
      status.textContent = 'Copied';
      timer = setTimeout(() => {
        icon.setAttribute('href', sprite + 'copy');
        button.classList.remove('copied');
        status.textContent = '';
      }, 2000);
    } catch {
      offerManualCopy(button, value, status);
    }
  });
}

for (const button of document.querySelectorAll('button[data-copy]')) {
  const source = document.getElementById(button.dataset.copy);
  wireCopy(button, () => source instanceof HTMLAnchorElement ? source.href : source.textContent);
}

for (const block of document.querySelectorAll('pre')) {
  const code = block.querySelector('code');
  const button = document.createElement('button');
  button.type = 'button';
  button.className = 'command-copy';
  button.setAttribute('aria-label', code.textContent.includes('\n') ? 'Copy commands' : 'Copy command');
  button.append(document.querySelector('.repo-copy .icon').cloneNode(true));
  const status = document.createElement('span');
  status.setAttribute('role', 'status');
  block.append(button, status);
  wireCopy(button, () => code.textContent);
}
