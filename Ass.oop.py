import copy


class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        return f"{self.building_number} {self.street}, {self.city}"


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self._tracking_code = tracking_code
        self.description = description  # goes through the setter (validation)
        self.weight = weight            # goes through the setter (validation)
        self._delivery_fee = delivery_fee
        self.destination = destination

    # TrackingCode: read-only
    @property
    def tracking_code(self):
        return self._tracking_code

    # Description: read/write with validation
    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        if not value or not value.strip():
            raise ValueError("Description can't be empty")
        self._description = value

    # Weight: read/write with validation
    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        if value <= 0:
            raise ValueError("Weight must be greater than 0")
        self._weight = value

    # DeliveryFee: public getter, private setter (no public setter)
    @property
    def delivery_fee(self):
        return self._delivery_fee

    # EstimatedCost: calculated property
    @property
    def estimated_cost(self):
        return self.delivery_fee + self.weight * 5

    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self._delivery_fee = new_fee

    def print_shipment(self):
        print(f"Tracking Code  : {self.tracking_code}")
        print(f"Description    : {self.description}")
        print(f"Weight         : {self.weight}")
        print(f"Delivery Fee   : {self.delivery_fee}")
        print(f"Destination    : {self.destination.get_full_address()}")
        print(f"Estimated Cost : {self.estimated_cost}")
        print("-" * 30)


class DeliveryCenter:
    def __init__(self):
        self._shipments = [None] * 10

    # indexer
    def __getitem__(self, index):
        if 0 <= index < len(self._shipments):
            return self._shipments[index]
        return None

    def __setitem__(self, index, shipment):
        if 0 <= index < len(self._shipments):
            self._shipments[index] = shipment

    def add_shipment(self, shipment):
        for i in range(len(self._shipments)):
            if self._shipments[i] is None:
                self._shipments[i] = shipment
                return True
        return False


def read_shipment(n):
    print(f"\n--- Shipment {n} ---")
    code = input("Tracking code: ")
    desc = input("Description: ")
    weight = float(input("Weight: "))
    fee = float(input("Delivery fee: "))
    city = input("City: ")
    street = input("Street: ")
    building = int(input("Building number: "))
    address = DeliveryAddress(city, street, building)
    return Shipment(code, desc, weight, fee, address)


def main():
    # a. Create a DeliveryCenter
    center = DeliveryCenter()

    # b + c. Read 3 shipments and add them
    for n in range(1, 4):
        center.add_shipment(read_shipment(n))

    # d. Print the three shipments using the indexer
    print("\n===== All Shipments =====")
    for i in range(3):
        center[i].print_shipment()

    # e. Ask for a tracking code
    search = input("\nEnter tracking code to search: ")

    # f. Print if found, otherwise "Shipment not found."
    found = None
    for i in range(10):
        s = center[i]
        if s is not None and s.tracking_code == search:
            found = s
            break
    if found:
        found.print_shipment()
    else:
        print("Shipment not found.")

   # g. Demonstrate DeliveryAddress copy behavior
    print("\n===== Copy Behavior =====")
    a = DeliveryAddress("basoos", "Elbnzina", 5)

    b = a  # same object (reference)
    b.city = "Paris"
    print("Reference copy (b = a):")
    print("a:", a.get_full_address())
    print("b:", b.get_full_address())

    a = DeliveryAddress("basoos", "Elbnzina", 5)
    c = copy.copy(a)  # independent copy
    c.city = "ELopour"
    print("\nReal copy (copy.copy):")
    print("a:", a.get_full_address())
    print("c:", c.get_full_address()) 


if __name__ == "__main__":
    main()