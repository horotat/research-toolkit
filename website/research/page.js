const button = document.querySelector('button');
const statusText = document.querySelector('[role=status]');
if (navigator.clipboard) {
  button.hidden = false;
  button.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(document.querySelector('#prompt').textContent);
      statusText.textContent = 'Copied';
    } catch {
      statusText.textContent = 'Select the prompt above to copy it manually.';
    }
  });
}
