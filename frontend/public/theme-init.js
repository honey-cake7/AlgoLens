// Apply the saved (or system) theme before first paint to avoid a light flash.
// A separate file, loaded without async/defer, so the page's security policy
// can forbid inline scripts.
(function () {
  try {
    var saved = localStorage.getItem('algolens-theme');
    var dark = saved ? saved === 'dark' : window.matchMedia('(prefers-color-scheme: dark)').matches;
    if (dark) document.documentElement.classList.add('dark');
  } catch (e) {}
})();
