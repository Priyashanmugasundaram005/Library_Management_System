# Copyright (c) 2026, priya and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Issued(Document):
    pass

@frappe.whitelist(allow_guest=True)
def issue():
	issue=frappe.get_all("Library Transactions",filters={'type':'Issue'},pluck='name')
	issued_books=[]
	frappe.log_error("11111",issue)
	for art in issue:
		book=frappe.get_doc("Library Transactions",art )
		frappe.log_error("22222",book.as_dict(True))
		for articles in book.article:
			if(articles.article not in issued_books):
				issued_books.append(articles.article)
	return issued_books
	


@frappe.whitelist(allow_guest=True)
def returned():
	issue=frappe.get_all("Library Transactions",filters={'type':'return'},pluck='name')
	issued_books=[]
	# frappe.log_error("11111",return)
	for art in issue:
		book=frappe.get_doc("Library Transactions",art )
		frappe.log_error("22222",book.as_dict(True))
		for articles in book.article:
			if(articles.article not in issued_books):
				issued_books.append(articles.article)
	return issued_books
	

			
			

            
# def issue():
# 	issue=frappe.get_all("Library Transactions",filters={'type':'return'},pluck='name')
# 	frappe.log_error("11111",issue)
# 	for art in issue:
# 		book=frappe.get_doc("Library Transactions",art.article)
# 		frappe.log_error("22222",book)
            


            
       
        
    
	
