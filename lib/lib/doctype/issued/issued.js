// Copyright (c) 2026, priya and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Issued", {
// 	refresh(frm) {

// 	},
// });
frappe.ui.form.on('Issued',
    {
        setup(frm) {
            let type;
            let issued_books;
            console.log("11111111111")
            // frappe.db.get_single_value("Library Settings", 'article_type')
            frappe.db.get_single_value('Library Settings', 'article_type')
                .then(article_type => {
                    type = article_type
                    console.log(type);
                    if (type == 'Issued') {
                        console.log("66666")
                        frappe.call({
                            method: 'lib.lib.doctype.issued.issued.issue',
                            callback: (r) => {
                                issued_books=r.message

                                console.log(r)
                                // issued_books=r.list
                            }
                        }

                        )
                    }
                    else {
                        frappe.call({

                            method: 'lib.lib.doctype.issued.issued.returned'
                        }

                        )

                    }
                    frm.set_query('article', 'article', () => {
                        return {
                            filters: {
                                name: ['in', issued_books]

                            }
                        }
                    })

                })
            // console.log("werfgthyn")
            // console.log(type);
            // if (type == 'Issued') {
            //     console.log("66666")
            //     frappe.call({
            //         method: 'lib.lib.doctype.issued.issued.issue',
            //         callback: (r) => {

            //             console.log(r)
            //             // issued_books=r.list
            //         }
            //     }

            //     )
            // }
            // else {
            //     frappe.call({

            //         method: 'lib.lib.doctype.issued.issued.returned'
            //     }

            //     )

            // }

            // frm.set_query('article', 'article', () => {
            //     return {
            //         filters: {
            //             name: ['in', issued_books]

            //         }
            //     }
            // })



            // frm.set_query('article', 'article', () => {
            //     return {
            //         filters: {
            //             name: '500 days of summer'
            //         }
            //     }
            // })


        }
    }
)