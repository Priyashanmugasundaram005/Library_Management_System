frappe.ui.form.on("User",{
    refresh(frm){
        frm.add_custom_button(("Send mail"),function(){
            frappe.call({
                method:"lib.core_hooks.mail.send",args:{email:frm.doc.email}
            })
        })
    }
}

)