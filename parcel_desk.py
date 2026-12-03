"""STUDENT-DESIGNED CLASS: Campus Parcel Pickup Desk.

Design and implement the class ParcelDesk completely on your own.
No class, attribute or method skeleton is supplied in this file.

Required public interface (see exam handout and test_system.py):

    ParcelDesk()
    register(tracking_id: str, owner: str) -> Parcel
    find(tracking_id: str) -> Parcel
    pending_for(owner: str) -> list[str]
    pickup(tracking_id: str, owner: str) -> str
    history() -> list[str]
    __len__() -> int

Receipts are strings such as "Receipt #1: PK-10 (Mali)".
No PickupRecord class exists in this revised two-class exam.

You may import Parcel from parcel.py and choose your own private data
structures, validation, and helper methods.  Do not edit test_system.py.
"""
from parcel import Parcel
# Write the entire ParcelDesk class below.
class ParcelDesk:
    def __init__(self):
        self._collect_parcell = []
        self.historys = []

    def register(self,id,owner):
        for row in self._collect_parcell:
            if row.id == id:
                raise ValueError('Cannot be same id')
        parcel = Parcel(id,owner)
        self._collect_parcell.appned(parcel)
        return parcel

    def find(self,id):
        for row in self._collect_parcell:
            if row.tracking_id == id:
                return row
        raise KeyError('missing tracking ID')

    def pending_for(self,owner):
        pending = []
        for row in self._collect_parcell:
            if row._collected == False:
                pending.append(row._tracking_id)

        return pending
    
    def pickup(self,id,owner):
        product = self.find(id)
        if product._owner != owner and product._collected != False:
            raise ValueError('must the owner and not collected yet')
        else:
            product._collected = True
            receipt = product.__str__()
            self.historys.append(receipt)
            return receipt
        
    def history(self):
        for row in self.history:
            print(row)

# i have think the desk is the owner name that can have many of the thing that they still pending 
    def len(self,desk):
        pending_parcel = self.pending_for(desk)
        len(pending_parcel)




