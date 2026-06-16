import hashlib
import time

class SmartEscrow:
    def __init__(self, buyer_address, seller_address, amount, arbiter_address=None):
        self.buyer = buyer_address
        self.seller = seller_address
        self.amount = amount
        self.arbiter = arbiter_address
        self.state = "CREATED" # CREATED, FUNDED, RELEASED, REFUNDED
        self.funds_held = 0
        self.transactions = []
        print(f"Escrow created for {amount} between {buyer_address} and {seller_address}")

    def fund(self, sender_address, payment_hash):
        # In a real blockchain, this would involve checking the actual crypto transfer.
        # Here, we simulate by checking if the sender is the buyer and the hash matches.
        if sender_address != self.buyer:
            print("Error: Only the buyer can fund the escrow.")
            return False
        # Simulate checking the payment hash against a pre-agreed secret (not shown here for simplicity)
        # For this example, we'll just assume the payment is valid if the buyer funds.
        self.funds_held = self.amount
        self.state = "FUNDED"
        self.transactions.append((time.time(), "FUNDED", self.amount))
        print(f"Escrow funded with {self.amount}. State: {self.state}")
        return True

    def release_funds(self, sender_address):
        if self.state != "FUNDED":
            print("Error: Escrow is not funded yet.")
            return False
        if sender_address == self.buyer:
            # Buyer agrees, release to seller
            self.state = "RELEASED"
            self.funds_held = 0
            self.transactions.append((time.time(), "RELEASED to SELLER", self.amount))
            print(f"Funds released to seller. State: {self.state}")
            return True
        elif sender_address == self.seller and self.arbiter:
            # Seller requests release, arbiter must approve
            print(f"Seller requests release. Arbiter {self.arbiter} must approve.")
            # In a real scenario, arbiter would have a method to approve.
            # For this example, we'll simulate arbiter approval.
            print("Simulating arbiter approval...")
            self.state = "RELEASED"
            self.funds_held = 0
            self.transactions.append((time.time(), "RELEASED to SELLER (via Arbiter)", self.amount))
            print(f"Funds released to seller by arbiter. State: {self.state}")
            return True
        else:
            print("Error: Only buyer or seller (with arbiter) can request release.")
            return False

    def refund_funds(self, sender_address):
        if self.state != "FUNDED":
            print("Error: Escrow is not funded yet.")
            return False
        if sender_address == self.buyer:
            # Buyer requests refund
            self.state = "REFUNDED"
            self.funds_held = 0
            self.transactions.append((time.time(), "REFUNDED to BUYER", self.amount))
            print(f"Funds refunded to buyer. State: {self.state}")
            return True
        elif sender_address == self.seller and self.arbiter:
            # Seller requests refund, arbiter must approve
            print(f"Seller requests refund. Arbiter {self.arbiter} must approve.")
            # Simulate arbiter approval for refund
            print("Simulating arbiter approval for refund...")
            self.state = "REFUNDED"
            self.funds_held = 0
            self.transactions.append((time.time(), "REFUNDED to BUYER (via Arbiter)", self.amount))
            print(f"Funds refunded to buyer by arbiter. State: {self.state}")
            return True
        else:
            print("Error: Only buyer or seller (with arbiter) can request refund.")
            return False

    def get_state(self):
        return self.state

    def get_transactions(self):
        return self.transactions

# --- Simulation --- 

# Scenario 1: Successful transaction (Buyer releases funds)
print("--- Scenario 1: Successful Transaction ---")
escrow1 = SmartEscrow("buyer_alice", "seller_bob", 100, "arbiter_charlie")

# Buyer funds the escrow
escrow1.fund("buyer_alice", hashlib.sha256(b"secret_payment_info").hexdigest())

# Buyer agrees and releases funds to seller
escrow1.release_funds("buyer_alice")

print("\nFinal State:", escrow1.get_state())
print("Transactions:", escrow1.get_transactions())

print("\n" + "="*30 + "\n")

# Scenario 2: Refund (Buyer requests refund)
print("--- Scenario 2: Refund ---")
escrow2 = SmartEscrow("buyer_david", "seller_eve", 50)

escrow2.fund("buyer_david", hashlib.sha256(b"another_secret").hexdigest())
escrow2.refund_funds("buyer_david")

print("\nFinal State:", escrow2.get_state())
print("Transactions:", escrow2.get_transactions())

print("\n" + "="*30 + "\n")

# Scenario 3: Arbiter involvement (Seller requests release, arbiter approves)
print("--- Scenario 3: Arbiter Release ---")
escrow3 = SmartEscrow("buyer_frank", "seller_grace", 200, "arbiter_heidi")

escrow3.fund("buyer_frank", hashlib.sha256(b"payment_for_goods").hexdigest())

# Seller requests release, arbiter approves (simulated)
escrow3.release_funds("seller_grace")

print("\nFinal State:", escrow3.get_state())
print("Transactions:", escrow3.get_transactions())
