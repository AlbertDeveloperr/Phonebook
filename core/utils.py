def next_id(contacts):
    return max((c.get('id',0) for c in contacts),default=0) + 1


def find_contact_by_id(contacts, cid):
    for c in contacts:
        if c['id'] == cid:
            return c
    return None