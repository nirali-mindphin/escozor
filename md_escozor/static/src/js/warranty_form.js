/** @odoo-module **/

import publicWidget from "@web/legacy/js/public/public_widget";

publicWidget.registry.WarrantyFormValidation = publicWidget.Widget.extend({
    selector: '.s_website_form',

    events: {
        'change .agree-check': '_onCheckboxChange',
    },

    start() {
        this._toggleSubmit();
        return this._super(...arguments);
    },

    _onCheckboxChange() {
        this._toggleSubmit();
    },

    _toggleSubmit() {
        const allChecked = this.$('.agree-check').toArray()
            .every(el => el.checked);

        this.$('.s_website_form_send').prop('disabled', !allChecked);
    },
});
