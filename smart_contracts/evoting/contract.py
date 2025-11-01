from algopy import ARC4Contract, UInt64, String, Account, Txn, Global, BoxMap
from algopy.arc4 import abimethod

class EVoting(ARC4Contract):
    def __init__(self) -> None:
        self.candidates = BoxMap(String, UInt64) # Menyimpan kandidat dan jumlah suara (menggunakan BoxMap)
        self.voters = BoxMap(Account, UInt64)# Menyimpan siapa saja yang sudah voting
        self.admin = Global.creator_address # Admin = pembuat kontrak

    @abimethod()
    def add_candidate(self, name: String) -> None:
        """
        Tambah kandidat baru, hanya admin
        """
        assert Txn.sender == self.admin, "Hanya admin yang boleh menambah kandidat"
        self.candidates[name] = UInt64(0)

    @abimethod()
    def vote(self, candidate: String) -> None:
        """
        Voting untuk kandidat tertentu
        """
        # BoxMap doesn't expose a .contains method for the typechecker;
        # use the `in` / `not in` operator which maps to __contains__.
        assert Txn.sender not in self.voters, "Kamu sudah voting!"
        assert candidate in self.candidates, "Kandidat tidak ditemukan!"

        self.candidates[candidate] = self.candidates[candidate] + UInt64(1)
        self.voters[Txn.sender] = UInt64(1)

    @abimethod()
    def get_votes(self, candidate: String) -> UInt64:
        """
        Lihat jumlah suara kandidat
        """
        assert candidate in self.candidates, "Kandidat tidak ditemukan!"
        return self.candidates[candidate]
