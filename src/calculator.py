def divide(a, b):
    return a / b

def calculate_total(prices):
    total = 0
    for price in prices:
        total += price
    return total

def get_user(users, user_id):
    for user in users:
        if user["id"] == user_id:
            return user
#test comment
# Retest Forge GitHub review with updated token permissions.