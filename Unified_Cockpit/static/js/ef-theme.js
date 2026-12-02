/* ElectreeFi Cockpit theme switch (dark is the default).
   Loaded in <head> BEFORE the stylesheets so the saved theme applies before the first paint. */
(function () {
  var saved = null;
  try { saved = localStorage.getItem('ef-theme'); } catch (e) { /* private mode: keep default */ }
  document.documentElement.setAttribute('data-theme', saved === 'light' ? 'light' : 'dark');
})();

window.efToggleTheme = function () {
  var next = document.documentElement.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
  document.documentElement.setAttribute('data-theme', next);
  try { localStorage.setItem('ef-theme', next); } catch (e) { /* not saved, still switched */ }
  document.querySelectorAll('.ef-theme-btn').forEach(function (b) {
    b.title = next === 'light' ? 'Light theme (click for dark)' : 'Dark theme (click for light)';
  });
};

document.addEventListener('DOMContentLoaded', function () {
  var light = document.documentElement.getAttribute('data-theme') === 'light';
  document.querySelectorAll('.ef-theme-btn').forEach(function (b) {
    b.title = light ? 'Light theme (click for dark)' : 'Dark theme (click for light)';
  });
});
