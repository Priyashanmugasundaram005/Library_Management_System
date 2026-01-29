# Copyright (c) 2026, priya and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.model.docstatus import DocStatus


class LibraryTransactions(Document):

	# def before_save(self):
	# 	self.collect_issue()

	def before_submit(self):
		if self.type=="Issue":
			# self.validate_max()
			for article in self.article:
				article=frappe.get_doc("Article",article.article)
				article.status="Issued"
				article.save()
			
			

		elif self.type=="return":
			# self.return_value()
			self.validate_return()
			for article in self.article:
				article=frappe.get_doc("Article",article.article)
				article.status="Available"
				article.save()

	def on_submit(self):
		if self.type=="Issue":
			self.issue_quantity()
		elif self.type=="return":
			self.return_quantity()

		
	def validate_issue(self):
		self.validate_membership()
		self.collect_issue()
		for article in self.article:
			article=frappe.get_doc("Article",article.article)

			if article.available_quantity==0:
				frappe.throw("Article already issued")


	def validate_return(self):
		# issue=frappe.get_doc("Library Transactions",self.library_member)
		# for article in issue.article:
		# 	article.issued_quantity+=article.requirement

		for article in self.article:

			article=frappe.get_doc("Article",article.article)
			frappe.log_error(f"0000011{article.issued_quantity}")
			if article.issued_quantity==0:
				frappe.throw("Article is not issued")

	# def return_value(self):
	# 	issue=frappe.get_doc("Library Transactions",self.library_member)
	# 	for art in issue.article:
	# 		for article in self.article:
	# 			article=frappe.get_doc("Article",article.article)

	# 			if(art.article==article.article):
	# 				article.issued_quantity+=article.requirement


	# def validate_max(self):
	# 	max_issued=frappe.db.get_single_value("Library Settings","max_issued")
	# 	count=frappe.db.count(
		# 	"Library Transactions",
		# 	{
		# 		"library_member":self.library_member,
		# 		"type":"Issue",
		# 		"docstatus":DocStatus.submitted(),
		# 	},
		# )
		# if count >= max_issued:
		# 	frappe.throw("Limit reached")
	def validate(self):
		count=0
		if self.type=="Issue":
			if len(self.article)==0:
				frappe.throw("Add atleast one book")
		else:
			self.validate_return_book()

	def validate_return_book(self):

		issued_books=self.collect_issue()
		returned_books=self.collect_return()
		issue=self.issued_books(issued_books,returned_books)
		if len(issue)==0:
			frappe.msgprint("No book is issued")
		returned={
			# frappe.log_error("222222")
			row.article:row.return_quantity
			for row in self.article
			
		}
		frappe.log_error("222222")
		self.set("article",[])

		for books in issue:
			row=self.append("article")
			available_copy=frappe.db.get_value("Article",{
				"article":books["article"]
			},
			"available_quantity"
			)
			row.article=books["article"]
			row.available_quantity=available_copy
			row.issue_quantity=books["quantity"]
			row.return_quantity=returned.get(books["article"],0)

	

	def validate_membership(self):
		validate_membership=frappe.db.exists(
			"Libarary Membership",
			
			{
				"library_member":self.library_member,
				"docstatus":DocStatus.submitted(),
				"from_date":("<",self.date_of_transaction),
				"to_date":(">",self.date_of_transaction),
			},
		)

	if not validate_membership:
		frappe.throw("The person doesnt have a valid membership")

	def issue_quantity(self):
		for row in self.article:
			article=frappe.get_doc("Article",row.article)
			# art=frappe.get_doc("Library Transactions",article.article)
			article.issued_quantity+=row.issue_quantity
			article.available_quantity=(
			article.no_of_quantity-article.issued_quantity)
			article.save()
		
	def return_quantity(self):
		for row in self.article:
			article=frappe.get_doc("Article",row.article)
			# art=frappe.get_doc("Library Transactions",article.article)
			article.issued_quantity-=row.return_quantity
			article.available_quantity=(
			article.no_of_quantity-article.issued_quantity)
			article.save()


	def collect_issue(self):

		parents = frappe.get_all(
			"Library Transactions",
			filters={
				"docstatus": 1,
				"type": "Issue",
				"library_member": self.library_member
			},
			pluck="name"
			)
		issue=frappe.get_all(
			"Art",
			filters=[
				['parent','in',parents]
				],
				fields=["article","issue_quantity"])
		result={}
		for row in issue:
			article=row['article']
			qty=row['issue_quantity']

			if article in result:
				result[article]+=qty
			else:
				result[article]=qty

		final_val=[
			{"article":article,"quantity":qty}
			for article,qty in result.items()
		]
		frappe.log_error("3333",final_val)
		return final_val
	
	
	def collect_return(self):

		parents = frappe.get_all(
			"Library Transactions",
			filters={
				"docstatus": 1,
				"type": "return",
				"library_member": self.library_member
			},
			pluck="name"
			)
		
		issue=frappe.get_all(
			"Art",
			filters=[
				['parent','in',parents]
				],
				fields=["article","return_quantity"])
		result={}
		for row in issue:
			article=row['article']
			qty=row['return_quantity']

			if article in result:
				result[article]+=qty
			else:
				result[article]=qty

		final_val=[
			{"article":article,"quantity":qty}
			for article,qty in result.items()
		]
		
		return final_val
	
	def issued_books(self,issued_books,returned_books,):
		result={}
		for row in issued_books:
			article=row["article"]
			qty=row["quantity"]
			result[article]=result.get(article,0)+qty

		for row in returned_books:
			article=row["article"]
			qty=row["quantity"]
			result[article]=result.get(article,0)-qty

		final_list=[{"article":article,"quantity":qty}
			  for article,qty in result.items()
			  if qty>0]
		return final_list

				
	
