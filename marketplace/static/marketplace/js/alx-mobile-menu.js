document.addEventListener("DOMContentLoaded", function () {

    const navigation = document.querySelector(
        "header nav, nav"
    );

    if (!navigation || navigation.dataset.alxMenuReady) return;

    navigation.dataset.alxMenuReady = "true";
    navigation.classList.add("alx-mobile-navigation");
    navigation.dataset.expanded = "false";

    if (!navigation.id) {
        navigation.id = "alx-primary-navigation";
    }

    const button = document.createElement("button");

    button.type = "button";
    button.className = "alx-menu-toggle";
    button.textContent = "\u2630 Menu";
    button.setAttribute("aria-expanded", "false");
    button.setAttribute("aria-controls", navigation.id);

    navigation.before(button);

    function setExpanded(expanded) {
        navigation.dataset.expanded = String(expanded);
        button.setAttribute("aria-expanded", String(expanded));
        button.textContent = expanded
            ? "\u2715 Close Menu"
            : "\u2630 Menu";
    }

    button.addEventListener("click", function () {
        setExpanded(navigation.dataset.expanded !== "true");
    });

    navigation.addEventListener("click", function (event) {
        if (event.target.closest("a")) {
            setExpanded(false);
        }
    });

    document.addEventListener("keydown", function (event) {
        if (event.key === "Escape" &&
            navigation.dataset.expanded === "true") {
            setExpanded(false);
            button.focus();
        }
    });
});
