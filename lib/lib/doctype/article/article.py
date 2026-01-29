# Copyright (c) 2026, priya and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document
from frappe.model.docstatus import DocStatus


class Article(Document):
	def validate(self):
		self.available_quantity=self.no_of_quantity-self.issued_quantity

	def on_submit(self):
		if self.available_quantity>0:
			self.status="Available"

		
	
		

