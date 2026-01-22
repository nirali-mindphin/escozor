/** @odoo-module **/

import publicWidget from "@web/legacy/js/public/public_widget";

publicWidget.registry.HelpdeskOrderSource = publicWidget.Widget.extend({
    selector: '#helpdesk_ticket_form',

    events: {
        'change .order-source': '_onChangeSource',
    },

    start() {
        this._toggle('amazon');
        return this._super(...arguments);
    },

    _onChangeSource(ev) {
        this._toggle(ev.currentTarget.value);
    },

    _toggle(source) {
        this.$('.order-source-block').addClass('d-none');
        this.$('.order-source-block[data-source="' + source + '"]')
            .removeClass('d-none');
    },
});


document.addEventListener("DOMContentLoaded", function () {

    const form = document.getElementById("helpdesk_ticket_form");
    if (!form) return;

    const checkboxes = form.querySelectorAll(".agree-check");
    const submitBtn = form.querySelector(".s_website_form_send");

    function toggleSubmit() {
        const allChecked = Array.from(checkboxes).every(cb => cb.checked);
        submitBtn.disabled = !allChecked;
    }

    checkboxes.forEach(cb => {
        cb.addEventListener("change", toggleSubmit);
    });

    toggleSubmit(); // initial state
});