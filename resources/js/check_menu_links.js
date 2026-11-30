/*
 * Async WebDriver script: checks every link in the ElectreeFi sidebar menu.
 *
 * Called from Robot with:  Execute Async Javascript    ${script}    ARGUMENTS    ${group_ids}
 *   arguments[0] = JSON array of SuperParent ids to check (e.g. ["SuperParent_402"]),
 *                  "ALL" for every group, "OTHERS:<json array>" for every group NOT in the array,
 *                  "LINKS:<json array>" for the menu links with these element ids (e.g. ["Parent_403"]),
 *                  or "LINKS_OTHERS:<json array>" for every menu link whose id is NOT in the array.
 *   last argument = WebDriver callback.
 *
 * Each link is requested with the logged-in session (fetch, same cookies) and reported as broken when:
 *   - the HTTP status is not 2xx (e.g. 404 / 500), or
 *   - it ends up on the login page (session/permission problem), or
 *   - the page text looks like a server error page.
 * Returns a JSON string: [{group, groupId, name, href, status, finalUrl, title, problem}]
 */
var done = arguments[arguments.length - 1];
var selector = arguments[0];

var ERROR_TEXT = /page not found|page can.t be found|resource cannot be found|server error in|runtime error|an unhandled exception|an error occurred while processing|http error \d{3}|404 not found|403 forbidden|401 unauthorized|400 bad request|bad gateway|service unavailable|gateway time-?out|internal server error/i;
var CONCURRENCY = 4;

function groupName(g) {
    var label = g.querySelector('.mastermenu');
    return (label ? label.textContent : g.textContent).replace(/\s+/g, ' ').trim();
}

function collectLinks() {
    var groups = Array.prototype.slice.call(document.querySelectorAll('a[id^="SuperParent_"]'));
    var wanted;
    var linkFilter = function () { return true; };
    if (selector.indexOf('LINKS:') === 0 || selector.indexOf('LINKS_OTHERS:') === 0) {
        var others = selector.indexOf('LINKS_OTHERS:') === 0;
        var linkIds = JSON.parse(selector.substring(others ? 13 : 6));
        wanted = function () { return true; };
        linkFilter = function (id) { return others ? linkIds.indexOf(id) < 0 : linkIds.indexOf(id) >= 0; };
    } else if (selector === 'ALL') {
        wanted = function () { return true; };
    } else if (selector.indexOf('OTHERS:') === 0) {
        var known = JSON.parse(selector.substring(7));
        wanted = function (id) { return known.indexOf(id) < 0; };
    } else {
        var ids = JSON.parse(selector);
        wanted = function (id) { return ids.indexOf(id) >= 0; };
    }
    var items = [];
    groups.forEach(function (g) {
        if (!wanted(g.id)) { return; }
        var gname = groupName(g);
        var own = g.getAttribute('href');
        if (own && own.charAt(0) === '/' && linkFilter(g.id)) {
            items.push({id: g.id, group: gname, groupId: g.id, name: gname, href: own});
        }
        var sub = document.getElementById(g.getAttribute('aria-controls') || '');
        if (sub) {
            sub.querySelectorAll('a[href]').forEach(function (a) {
                var href = a.getAttribute('href');
                if (!href || href.charAt(0) !== '/' || !linkFilter(a.id)) { return; }
                var label = a.querySelector('span');
                items.push({id: a.id, group: gname, groupId: g.id, name: (label ? label.textContent : a.textContent).trim(), href: href});
            });
        }
    });
    return items;
}

function check(item) {
    return fetch(item.href, {credentials: 'include', redirect: 'follow', cache: 'no-store'})
        .then(function (r) {
            return r.text().then(function (html) {
                var doc = new DOMParser().parseFromString(html, 'text/html');
                var text = doc.body ? doc.body.textContent.replace(/\s+/g, ' ') : '';
                item.status = r.status;
                item.finalUrl = r.url.replace(location.origin, '');
                item.title = (doc.title || '').trim();
                if (!r.ok) {
                    item.problem = 'HTTP ' + r.status;
                } else if (/\/Account\/Login/i.test(item.finalUrl) && !/\/Account\/Login/i.test(item.href)) {
                    item.problem = 'Redirected to login page';
                } else if (ERROR_TEXT.test(item.title) || ERROR_TEXT.test(text.substring(0, 3000))) {
                    item.problem = 'Error page shown: ' + (item.title || text.substring(0, 120));
                } else {
                    item.problem = null;
                }
                return item;
            });
        })
        .catch(function (e) {
            item.status = 0;
            item.problem = 'Request failed: ' + e;
            return item;
        });
}

var queue = collectLinks();
var results = [];
var next = 0;

function worker() {
    if (next >= queue.length) { return Promise.resolve(); }
    var item = queue[next++];
    return check(item).then(function (r) { results.push(r); return worker(); });
}

var workers = [];
for (var i = 0; i < CONCURRENCY; i++) { workers.push(worker()); }
Promise.all(workers).then(function () {
    results.sort(function (a, b) { return queue.indexOf(a) - queue.indexOf(b); });
    done(JSON.stringify(results));
});
