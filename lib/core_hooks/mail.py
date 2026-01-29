import frappe
from frappe.core.doctype.user.user import User
# from frappe.document import Document


class over(User):
    def validate(self):
        self.set_full_name()
        # self.validate_username()

    def set_full_name(self):
        self.full_name = " ".join(filter(None, [self.last_name, self.first_name]))
    
    # def validate_username(self):
    #     pass

@frappe.whitelist()
def get_all_roles():
	active_domains = frappe.get_active_domains()

	roles = frappe.db.sql(
		"""
		SELECT name
		FROM `tabRole`
		WHERE
			name NOT IN %(automatic_roles)s
			AND disabled = 0
			AND (
				IFNULL(restrict_to_domain, '') = ''
				OR restrict_to_domain IN %(active_domains)s
			)
		ORDER BY name
		""",
		{
			"automatic_roles": tuple(frappe.permissions.AUTOMATIC_ROLES),
			"active_domains": tuple(active_domains),
		},
		as_dict=True,
	)

	return [r["name"] for r in roles]


    


@frappe.whitelist()
def send(email):
    frappe.sendmail(recipients=[email],subject="Greetings",message="Welcome to Aerele")

@frappe.whitelist(allow_guest=True)
def book():
    frappe.log_error("2222222")
    book=frappe.new_doc("Book")
    frappe.log_error("3333333")

    book.book_name="It begins with us"
    frappe.log_error("5555")
    book.author_name="Yashini"
    # book.title="It ends with us"
    frappe.log_error("66666",book.as_dict(True))
    book.insert(ignore_permissions=True)

