# Copyright (c) 2026, priya and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import nowdate,add_days
from frappe.model.docstatus import DocStatus
from frappe.utils.pdf import get_pdf
from frappe.utils.file_manager import save_file


class LibararyMembership(Document):
	def before_save(self):

		subscription =frappe.get_doc("Subscription",self.subscription_type)
		today=nowdate()
		n=int(subscription.validity)
		self.to_date=add_days(today,n)
	
	# def validate(self):
	# 	frappe.log_error("00000000000","test")
		

	
		
	def on_cancel(self):
		if self.payment_entry:
			library = frappe.get_doc("Payment entry",self.payment_entry)
			library.db_set("library_membership",None)
			frappe.db.commit()
			
			if library:
				if library.docstatus==1:
					library.cancel()

			frappe.db.set_value("Libarary Membership",self.name,"payment_entry",None)
			frappe.db.commit()

	def on_submit(self):
		frappe.sendmail(recipients=[self.email],subject='Dummy',message='Hello')
	
	def on_submit(self):
		cart=[{
			'Name':self.library_member,
			'Subscription':self.subscription_type,
			'Till Validity':self.to_date
		}]
		html='<h1> Details from Library for your membership!</h1>'

		html+='<ol>'
		frappe.log_error("0000000")
		# frappe.log_error("111111",cart.item())
		for item in cart[0].items():
			html+=f'<li>{item}</li>'
		html+='<ol>'

		pdf = get_pdf(html)

		


		# frappe.local.response.filename='membership.pdf'
		# frappe.local.response.filecontent=get_pdf(html)
		# frappe.local.response.type="download"
		# file_doc = save_file(
        # fname="mem.pdf",
        # content=pdf,
        # dt="Libarary Membership",
        # dn=self.name,
        # is_private=0
		# )
		frappe.sendmail(recipients=['yashinishan2005@gmail.com'],subject='Invoice',message='Your membership is approved',attachments=[{"fname":'Membership.pdf',"fcontent":pdf}])

		
		

@frappe.whitelist()
def do_something():
	frappe.log_error("Button")
	frappe.msgprint("This is for test")

	frappe.enqueue('lib.lib.doctype.libarary_membership.libarary_membership.print',
				queue="long",
				timeout=3600
				)
	
def print():
	frappe.log_error("Testttt")

@frappe.whitelist()
def send():
	frappe.sendmail(recipients=['yashinishan2005@gmail.com'],subject='Dummy',message='Hello')
		

	
