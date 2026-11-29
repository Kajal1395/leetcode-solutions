/**
 * @param {string} s
 * @param {string} t
 * @return {boolean}
 */
var isIsomorphic = function (s, t) {
    if (s.length !== t.length) return false;
    let stmaps = new Map();
    let tsmaps = new Map();
    for (let i = 0; i < t.length; i++) {
        if (tsmaps.has(t[i])) {
            if (s[i] !== tsmaps.get(t[i])) return false;
        } else {
            tsmaps.set(t[i], s[i]);
        }

        if (stmaps.has(s[i])) {
            if (t[i] !== stmaps.get(s[i])) return false;
        } else {
            stmaps.set(s[i], t[i]);
        }
    }
    return true;
};