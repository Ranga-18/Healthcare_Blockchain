# 🏥 Blockchain-Based Secure and Patient-Centric Healthcare Records Management System

A secure healthcare record management system that leverages **Blockchain technology** to ensure the integrity, security, and controlled sharing of patient medical records. The application enables hospitals, doctors, patients, researchers, caretakers, and emergency personnel to securely manage and access healthcare information while preventing unauthorized modifications.

---

# 📖 Overview

Traditional healthcare systems often store patient records in centralized databases, making them vulnerable to unauthorized access, data tampering, and single points of failure.

This project addresses these challenges by integrating **Ethereum Blockchain** with a Flask-based web application. Patient records are securely managed, while blockchain ensures that stored information remains tamper-proof and traceable. The system also incorporates OTP authentication, secret-key verification, role-based access control, and time-limited access permissions for enhanced security.

---

# ✨ Features

* Secure patient registration and record management
* Blockchain-based storage and integrity verification
* Role-based authentication

  * Administrator
  * Doctor
  * Patient
  * Researcher
  * Nurse
  * Caretaker
  * Emergency User
* OTP-based login verification
* Secret key verification for accessing medical records
* Time-based access control for healthcare professionals
* Secure medical record upload and retrieval
* Email notifications for OTP and access approvals
* Request and approval workflow for accessing patient records

---

# 🛠️ Technologies Used

### Programming Language

* Python

### Backend

* Flask

### Frontend

* HTML
* CSS
* JavaScript
* Bootstrap

### Database

* MySQL

### Blockchain

* Ethereum
* Ganache
* Web3.py
* Solidity Smart Contracts

### Other Libraries

* SMTP (Email Service)
* Hashlib
* JSON
* SQLite (Limited Usage)

---

# 👥 User Roles

* **Administrator**

  * Registers patient information
  * Uploads patient details
  * Generates patient secret keys

* **Doctor**

  * Requests access to patient records
  * Uploads medical examination reports
  * Views authorized patient records

* **Patient**

  * Logs in using OTP verification
  * Approves doctor access requests
  * Controls access to personal medical records

* **Researcher**

  * Views permitted healthcare records

* **Nurse**

  * Accesses authorized patient information

* **Caretaker**

  * Approves emergency record access

* **Emergency User**

  * Requests emergency access to patient records

---

# 🔐 Security Features

* Blockchain-secured healthcare records
* SHA-based data integrity verification
* OTP authentication
* Secret key validation
* Role-based authorization
* Time-restricted record access
* Secure email notifications

---

# ⚙️ How It Works

1. Users register according to their role.
2. Patients are added by the administrator.
3. Patient records are securely stored.
4. Blockchain stores immutable healthcare data references.
5. Doctors request access to patient records.
6. Patients approve access requests.
7. Secret keys are shared securely after approval.
8. Doctors upload diagnosis and treatment details.
9. Emergency users request access through caretakers.
10. Authorized users can securely view patient information.

---

# 🚀 How to Run the Project

## Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/your-repository.git
cd your-repository
```

---

## Step 2: Install Required Python Packages

```bash
pip install flask web3 mysqlclient
```

If `mysqlclient` is not supported on your system, install:

```bash
pip install pymysql
```

---

## Step 3: Setup MySQL Database

* Start the MySQL server.
* Create a database named:

```text
healthcareblockchain
```

* Import the provided SQL database into MySQL.
* Update the database credentials in `Main.py` if necessary.

---

## Step 4: Start Ganache

* Launch Ganache.
* Start a local Ethereum workspace.
* Ensure the RPC server is running on:

```text
http://127.0.0.1:9545
```

* Deploy the smart contract.
* Place the generated `CounterFeit.json` file inside the project directory.
* Update the contract address in `Main.py` if required.

---

## Step 5: Run the Application

Execute:

```bash
python Main.py
```

Open your browser and navigate to:

```text
http://127.0.0.1:5000
```

---

# 👨‍💻 Author

**Ranganathan P**

Computer Science and Engineering

Areas of Interest:

* Artificial Intelligence
* Machine Learning
* Blockchain
* Cybersecurity
* Healthcare Technology

---

# 📜 License

This project is developed for educational and research purposes. You are welcome to use, modify, and extend it with appropriate attribution.

---

⭐ If you found this project helpful, consider giving it a star on GitHub!
