/* file: /js/scripts.js */

/* Detect the actual serving host, including for committed, pre-rendered tag pages. */
(function () {
    var productionHost = "gojimmypi.github.io";
    var testHost = "gojimmypi-test.github.io";
    var host = window.location.hostname;

    if (host === productionHost) {
        return;
    }

    function updateSiteIdentity() {
        /* Use the actual test logo instead of recoloring the production image.
         * Reminder gojimmypi-test.svg is also assigned in _includes/header.html */
        document.querySelectorAll("img.jimmy_logo").forEach(function (logo) {
            logo.src = "/images/gojimmypi-test.svg";
        });

        if (host !== testHost) {
            return;
        }

        var banner = document.querySelector(".preview-banner");
        if (!banner) {
            banner = document.createElement("div");
            banner.classList.add("preview-banner");
            document.body.insertBefore(banner, document.body.firstChild);
        }

        // Reuse a configured preview banner, if present, instead of duplicating it.
        banner.classList.add("test-site-banner");
        banner.textContent = "";

        // Some pre-rendered tag pages do not have a header logo.
        if (!document.querySelector("img.jimmy_logo")) {
            var logo = document.createElement("img");
            logo.className = "jimmy_logo test-site-banner-logo";
            logo.src = "/images/gojimmypi-test.svg";
            logo.alt = "";
            banner.appendChild(logo);
        }

        var label = document.createElement("strong");
        label.textContent = "TEST SITE";
        banner.appendChild(label);
        banner.appendChild(document.createTextNode(" - "));

        var link = document.createElement("a");
        // Keep the exact path, query and fragment, but always use the trusted production origin.
        link.href = "https://" + productionHost + window.location.pathname +
            window.location.search + window.location.hash;
        link.textContent = "View this page on the production site";
        banner.appendChild(link);
    }

    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", updateSiteIdentity, { once: true });
    } else {
        updateSiteIdentity();
    }
})();

/* NOTE: Similar (not identical) site UI init + cookies + lightbox code exists in js/global.infinite.toc.min.js.
   This file uses baseUrl = window.SITE_BASEURL || "", and has a slightly different ".toggle-link" handler. */

$(document).ready(function () {

    var baseUrl = window.SITE_BASEURL || "";

    // sidebar toggling responsive
    $('.sidebar-toggle').click(function () {
        $('.sidebar').toggleClass('open');
    });

    // Back to top link
    $('.backtotop').click(function () {
        $('body,html').animate({
            scrollTop: 0
        }, 500);
        return false;
    });

    // Responsive Menu - toggles the mobile / responsive navigation menu open and closed.
    $(".toggle-link").click(function () {

        var _TheActiveTheme = localStorage.getItem('theme');
        if (_TheActiveTheme == null || _TheActiveTheme == "dark")
        {
//            ToggleDarkModeItem('.active', true);
            $("#menu").toggleClass("active");
        }
        else
        {
            $("#menu").toggleClass("active");
        }

    });

    // Search
    $('a[href="#search"]').click(function () {
        $('#search').addClass('open');
        $('#search input').focus();
        $('body').addClass('overflow');
    });

    $('#search, #search button.close').on('click keyup', function (event) {
        if (event.target == this || event.target.className == 'close' || event.keyCode == 27) {
            $(this).removeClass('open');
            $('body').removeClass('overflow');
        }
    });

    var cookieLayout = getCookie("switch-style");
    if (cookieLayout != "") {
        $("#switch-style").attr("href", baseUrl + "/css/" + cookieLayout + ".css");
    }

    // Style Switch index layout
    $(".switch div").click(function () {
        var id = $(this).attr("id");

        // adjust link here
        $("#switch-style").attr("href", baseUrl + "/css/" + id + ".css");
        setCookie("switch-style", id, 365);
    });

    if ($('.articles').find('div.wrapper').length != 0) {
        $('.switch').hide();
    } else {
        $('.switch').show();
    }
});

/* NOTE: Similar (not identical) scroll hook exists in js/global.infinite.toc.min.js. */
$(window).scroll(function () {
    // scroll stuff
});

/* NOTE: Similar cookie helper functions exist in js/global.infinite.toc.min.js, but formatting differs. */
function setCookie(cname, cvalue, exdays) {
    var d = new Date();
    d.setTime(d.getTime() + (exdays * 24 * 60 * 60 * 1000));
    var expires = "expires=" + d.toUTCString();
    document.cookie = cname + "=" + cvalue + "; " + expires;
}

function getCookie(cname) {
    var name = cname + "=";
    var ca = document.cookie.split(';');
    for (var i = 0; i < ca.length; i++) {
        var c = ca[i];
        while (c.charAt(0) == ' ') c = c.substring(1);
        if (c.indexOf(name) == 0) return c.substring(name.length, c.length);
    }
    return "";
}

function checkCookie(cname) {
    var cookie = getCookie(cname);
    if (cookie != "") {
        alert("cookie is" + cookie);
    } else {
        alert("cookie unset");
    }
}

/* NOTE: Similar (not identical) lightbox init exists in js/global.infinite.toc.min.js. */
$(function () {
    var activityIndicatorOn = function () {
            $('<div id="imagelightbox-loading"><div></div></div>').appendTo('body');
        },
        activityIndicatorOff = function () {
            $('#imagelightbox-loading').remove();
        },

        // OVERLAY
        overlayOn = function () {
            $('<div id="imagelightbox-overlay"></div>').appendTo('body');
        },
        overlayOff = function () {
            $('#imagelightbox-overlay').remove();
        },

        // CLOSE BUTTON
        closeButtonOn = function (instance) {
            $('<button type="button" id="imagelightbox-close" title="Close"><i class="fa fa-times-circle"></i></button>').appendTo('body').on('click touchend', function () {
                $(this).remove();
                instance.quitImageLightbox();
                return false;
            });
        },
        closeButtonOff = function () {
            $('#imagelightbox-close').remove();
        },

        // CAPTION
        captionOn = function () {
            var description = $('a[href="' + $('#imagelightbox').attr('src') + '"] img').attr('alt');
            if (description.length > 0)
                $('<div id="imagelightbox-caption">' + description + '</div>').appendTo('body');
        },
        captionOff = function () {
            $('#imagelightbox-caption').remove();
        },

        // NAVIGATION
        navigationOn = function (instance, selector) {
            var images = $(selector);
            if (images.length) {
                var nav = $('<div id="imagelightbox-nav"></div>');
                for (var i = 0; i < images.length; i++)
                    nav.append('<button type="button"></button>');
                nav.appendTo('body');
                nav.on('click touchend', function () {
                    return false;
                });
                var navItems = nav.find('button');
                navItems.on('click touchend', function () {
                        var $this = $(this);
                        if (images.eq($this.index()).attr('href') != $('#imagelightbox').attr('src'))
                            instance.switchImageLightbox($this.index());
                        navItems.removeClass('active');
                        navItems.eq($this.index()).addClass('active');
                        return false;
                    })
                    .on('touchend', function () {
                        return false;
                    });
            }
        },
        navigationUpdate = function (selector) {
            var items = $('#imagelightbox-nav button');
            items.removeClass('active');
            items.eq($(selector).filter('[href="' + $('#imagelightbox').attr('src') + '"]').index(selector)).addClass('active');
        },
        navigationOff = function () {
            $('#imagelightbox-nav').remove();
        },

        // ARROWS
        arrowsOn = function (instance, selector) {
            var $arrows = $('<button type="button" class="imagelightbox-arrow imagelightbox-arrow-left"></button><button type="button" class="imagelightbox-arrow imagelightbox-arrow-right"></button>');
            $arrows.appendTo('body');
            $arrows.on('click touchend', function (e) {
                e.preventDefault();
                var $this = $(this),
                    $target = $(selector + '[href="' + $('#imagelightbox').attr('src') + '"]'),
                    index = $target.index(selector);

                if ($this.hasClass('imagelightbox-arrow-left')) {
                    index = index - 1;
                    if (!$(selector).eq(index).length)
                        index = $(selector).length;
                } else {
                    index = index + 1;
                    if (!$(selector).eq(index).length)
                        index = 0;
                }
                instance.switchImageLightbox(index);
                return false;
            });
        },
        arrowsOff = function () {
            $('.imagelightbox-arrow').remove();
        };

    //  ALL COMBINED
    var selectorF = 'a[data-imagelightbox="f"]';
    var instanceF = $(selectorF).imageLightbox({
        onStart: function () {
            overlayOn();
            closeButtonOn(instanceF);
            arrowsOn(instanceF, selectorF);
        },
        onEnd: function () {
            overlayOff();
            captionOff();
            closeButtonOff();
            arrowsOff();
            activityIndicatorOff();
        },
        onLoadStart: function () {
            captionOff();
            activityIndicatorOn();
        },
        onLoadEnd: function () {
            captionOn();
            activityIndicatorOff();
            $('.imagelightbox-arrow').css('display', 'block');
        }
    });
});

