# Copyright (c) 2026, priya and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
#from datetime import date, timedelta
from frappe.model.docstatus import DocStatus


class Paymententry(Document):
	def before_submit(self):
		self.payment_status="Paid"

		library=frappe.get_doc("Libarary Membership",{"library_member":self.library_member})
		library.payment_status="Paid"
		library.save()
		# library.submit()

	def on_cancel(self):
		if self.library_membership:
			library = frappe.get_doc("Libarary Membership", self.library_membership)
			library.db_set("payment_entry",None)
			frappe.db.commit()
			if library.docstatus==1:
				library.cancel()

			frappe.db.set_value("Payment entry",self.name,"library_membership",None)
			frappe.db.commit()
		