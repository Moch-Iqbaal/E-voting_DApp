# 🗳 E-Voting dApp on Algorand

A decentralized voting application built on the Algorand blockchain that enables secure, transparent, and verifiable voting.

## 📝 Project Description

This E-Voting dApp is a blockchain-based voting system that ensures:
- One vote per account
- Transparent vote counting
- Immutable record of votes
- Admin-controlled candidate registration

## 🔧 What it Does

The application allows:
- Administrators to add candidates
- Users to cast votes for their preferred candidates
- Anyone to view real-time vote counts
- Prevents double-voting through blockchain verification

## ✨ Features

### Smart Contract Features
- **Secure Voting**: One vote per Algorand account
- **Candidate Management**: Admin-controlled candidate registration
- **Vote Tracking**: Real-time vote counting per candidate
- **Transparency**: All votes are verifiable on-chain
- **BoxMap Storage**: Efficient on-chain storage of votes and candidates

### Technical Features
- Built with AlgoKit and ARC4 contract standards
- Uses BoxMap for efficient state management
- Includes generated TypeScript client for easy integration
- Comprehensive deployment scripts

## 🔗 Deployed Smart Contract

- **Network**: Algorand TestNet
- **Application ID**: 748955815
- **Explorer Link**: [View on Lora](https://lora.algokit.io/testnet/application/748955815)

## 🚀 Methods

### For Admin
```python
add_candidate(name: String) -> None
```
- Adds a new candidate to the voting system
- Only callable by the admin (contract creator)

### For Voters
```python
vote(candidate: String) -> None
```
- Cast a vote for your preferred candidate
- One vote per account enforced by the contract

### Public Views
```python
get_votes(candidate: String) -> UInt64
```
- Get the current vote count for any candidate
- Publicly accessible

## 🛠 Technical Implementation

The smart contract is implemented using:
- Algorand ARC4 standards
- BoxMap for efficient storage
- Python with AlgoKit framework

Core storage:
```python
self.candidates = BoxMap(String, UInt64)  # Candidate name -> vote count
self.voters = BoxMap(Account, UInt64)     # Voter address -> voting status
self.admin = Global.creator_address       # Admin control
```

## 🏗 Project Structure

```
EVoting/
├── smart_contracts/
│   ├── evoting/
│   │   ├── contract.py        # Main contract logic
│   │   └── deploy_config.py   # Deployment configuration
│   └── artifacts/            # Generated clients and ABIs
└── README.md
```

## 📊 Current Status

The smart contract is deployed and functional on Algorand TestNet. Current features implemented:
- ✅ Candidate registration (admin only)
- ✅ Secure voting mechanism
- ✅ Vote counting
- ⏳ Web UI (in development)

## 🔜 Next Steps

1. Web Interface Development
   - User-friendly voting interface
   - Wallet integration (AlgoSigner/WalletConnect)
   - Real-time vote counting display

2. Additional Features Planned
   - Voter registration system
   - Time-bound voting periods
   - Multiple election support

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📜 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

Built with ❤️ using AlgoKit and Algorand
