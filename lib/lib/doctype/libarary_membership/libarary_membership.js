// Copyright (c) 2026, priya and contributors
// For license information, please see license.txt

frappe.ui.form.on("Libarary Membership", {
	refresh(frm) {
        frm.add_custom_button(("Test"),function(){
            frappe.msgprint("Button clicked")
            frappe.call({
                method:"lib.lib.doctype.libarary_membership.libarary_membership.do_something",
            })
        })

        frm.add_custom_button(("Send mail"),function(){
            frappe.msgprint("Button clicked")
            frappe.call({
                method:"lib.lib.doctype.libarary_membership.libarary_membership.send",
            })
        })



	},
});


