/* Exercise the shared script against the DOM contract used by generated and static pages. */
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const source = fs.readFileSync(path.join(__dirname, "../js/scripts.js"), "utf8");
const styles = fs.readFileSync(path.join(__dirname,
    "../_sass/partials/components/_preview-banner.scss"), "utf8");

function element(tag) {
    return {
        tag,
        children: [],
        classList: new Set(),
        textContent: "",
        appendChild(child) { this.children.push(child); },
        insertBefore(child) { this.children.unshift(child); }
    };
}

function run(hostname, options = {}) {
    const root = element("html");
    const body = element("body");
    const existing = options.preview ? element("div") : null;
    if (existing) {
        existing.classList.add("preview-banner");
        existing.textContent = "Existing preview";
        body.children.push(existing);
    }
    const logo = options.logo ? element("img") : null;
    if (logo) {
        logo.src = "/images/gojimmypi.svg";
    }
    let ready;
    const document = {
        documentElement: root,
        body,
        readyState: options.ready ? "complete" : "loading",
        querySelector(selector) {
            if (selector === ".preview-banner") {
                return body.children.find(child => child.classList.has("preview-banner")) || null;
            }
            if (selector === "img.jimmy_logo") {
                return logo;
            }
            return null;
        },
        querySelectorAll(selector) {
            assert.equal(selector, "img.jimmy_logo");
            return logo ? [logo] : [];
        },
        createElement: element,
        createTextNode: text => ({ text }),
        addEventListener(event, callback, settings) {
            assert.equal(event, "DOMContentLoaded");
            assert.equal(settings.once, true);
            ready = callback;
        }
    };
    const window = {
        location: { hostname, pathname: options.pathname || "/tag/altera/",
            search: "?view=grid", hash: "#example" }
    };

    // Ignore unrelated jQuery handlers registered by scripts.js.
    const $ = () => ({ ready() {}, scroll() {} });
    vm.runInNewContext(source, { window, document, $ });
    if (ready) {
        ready();
    }

    return { body, existing, logo };
}

test("production keeps its original logo and does not add a test banner", () => {
    const { body, logo } = run("gojimmypi.github.io", { logo: true });
    assert.equal(logo.src, "/images/gojimmypi.svg");
    assert.equal(body.children.length, 0);
});

/* Reminder gojimmypi-test.svg is also set in liquid syntax in _includes/header.html, so if you change the test logo, update those too. */

test("test tag page gets a banner, fallback logo and corresponding production link", () => {
    const { body } = run("gojimmypi-test.github.io");
    assert.equal(body.children.length, 1);
    const banner = body.children[0];
    assert.equal(banner.classList.has("test-site-banner"), true);
    assert.equal(banner.children[0].className, "jimmy_logo test-site-banner-logo");
    assert.equal(banner.children[0].src, "/images/gojimmypi-test.svg");
    assert.equal(banner.children[1].textContent, "TEST SITE");
    assert.equal(banner.children[3].href, "https://gojimmypi.github.io/tag/altera/?view=grid#example");
});

test("test page reuses its preview banner and existing logo", () => {
    const { body, existing, logo } = run("gojimmypi-test.github.io", { preview: true, logo: true, ready: true, pathname: "/" });
    assert.equal(logo.src, "/images/gojimmypi-test.svg");
    assert.equal(body.children.length, 1);
    assert.equal(body.children[0], existing);
    assert.equal(existing.children[0].textContent, "TEST SITE");
    assert.equal(existing.children[2].href, "https://gojimmypi.github.io/?view=grid#example");
});

test("local preview and unrelated hosts use the test logo without claiming to be the test site", () => {
    for (const host of ["localhost", "127.0.0.1", "gojimmypi.github.io.example.com"]) {
        const { body, logo } = run(host, { logo: true });
        assert.equal(logo.src, "/images/gojimmypi-test.svg");
        assert.equal(body.children.length, 0);
    }
    assert.doesNotMatch(styles, /hue-rotate\(/);
});

test("a double-slash path cannot change the production link host", () => {
    const { body } = run("gojimmypi-test.github.io", { pathname: "//example.com/" });
    const link = body.children[0].children[3];
    assert.equal(new URL(link.href).hostname, "gojimmypi.github.io");
});
