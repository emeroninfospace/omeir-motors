import frappe


def execute():
    # Net Total is new; existing documents have no discount, so it equals their total.
    frappe.db.sql("""
        UPDATE `tabSubcontract Invoice`
        SET net_total = total_amount - IFNULL(discount_amount, 0)
        WHERE IFNULL(net_total, 0) = 0
    """)
    frappe.db.sql("""
        UPDATE `tabSubcontract Work Order`
        SET net_total = total_currency - IFNULL(discount_amount, 0)
        WHERE IFNULL(net_total, 0) = 0
    """)
