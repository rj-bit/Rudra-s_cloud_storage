# Rudra's Cloud Storage

Modern AWS S3 Desktop Cloud Storage Manager built using Python and CustomTkinter.

---

# Features

* Modern graphical desktop interface
* AWS S3 integration using Boto3
* Upload files to cloud
* Download files from cloud
* Delete files from cloud
* Search files inside S3 bucket
* Refresh bucket contents
* External user manual
* Bug reporting system
* Dedicated Contact window
* Automatic AWS CLI credential support
* Modern dark theme UI
* Responsive layout

---

# Technologies Used

## Frontend

* CustomTkinter
* Tkinter

## Backend

* Python

## Cloud Services

* AWS S3

## AWS SDK

* Boto3

## Image Processing

* Pillow (PIL)

---

# Screenshots

Add screenshots here later.

Example:

![Main Window](screenshots/main.png)

---

# Project Structure

```text
rudras-cloud-storage/
│
├── app.py
├── logo.png
├── README.md
└── requirements.txt
```

---

# Requirements

* Python 3.10+
* AWS Account
* AWS CLI
* Internet Connection
* S3 Bucket

---

# Installation

## 1. Clone Repository

```bash
git clone https://github.com/yourusername/rudras-cloud-storage.git
```

## 2. Enter Project Folder

```bash
cd rudras-cloud-storage
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Or manually:

```bash
pip install customtkinter boto3 pillow
```

---

# Install AWS CLI

Download AWS CLI from:

https://aws.amazon.com/cli/

---

# Configure AWS Credentials

Run:

```bash
aws configure
```

Enter:

* AWS Access Key
* AWS Secret Key
* AWS Region

---

# Required AWS Permissions

Your IAM user should have:

```json
s3:ListBucket
s3:GetObject
s3:PutObject
s3:DeleteObject
```

---

# Running the Application

```bash
python app.py
```

---

# Application Overview

## Upload Files

Upload local files directly to AWS S3.

---

## Download Files

Download cloud files to the local system.

---

## Delete Files

Delete files directly from the connected AWS S3 bucket.

A confirmation dialog is displayed before deletion to help prevent accidental data loss.

---

## Search Files

Search files inside the S3 bucket using prefix search.

---

## Refresh Bucket

Reload bucket contents instantly.

---

## User Manual

External User Manual

* Installation guide
* Upload instructions
* Download and delete instructions
* AWS integration guide
* Troubleshooting help

---

## Bug Reporting

Built-in bug reporting system.

Users can submit bug descriptions through the application interface.

---

## Contact Window

Dedicated Contact window containing:

* Support Email
* GitHub Information
* Website Information
* Project Contact Details

Accessible through the Contact button in the main interface.

---

# Supported File Types

* Images
* Videos
* ZIP files
* PDFs
* Documents
* Audio files
* Source code
* Any general file type

---

# AWS Integration

The application automatically:

1. Loads AWS CLI credentials
2. Connects to AWS S3
3. Retrieves available buckets
4. Uses the first available bucket
5. Displays cloud files
6. Supports upload, download, search, and deletion operations

---

# User Interface

## Navbar

Contains:

* Logo
* Application Name
* Active Bucket Name

---

## Search Area

Contains:

* Search Bar
* Search Button
* Download Button
* Delete Button

---

## Action Buttons

* Upload
* Refresh
* User Manual
* Report Bug
* Contact

---

## File Display Area

Displays:

* File names
* File sizes
* Bucket contents

---

# Security Notes

* AWS credentials are handled locally
* No credentials are stored inside the application
* IAM policies control access
* AWS encryption can be used
* Delete operations require explicit user confirmation

---

# Troubleshooting

## AWS Credentials Not Found

Run:

```bash
aws configure
```

---

## No S3 Buckets Found

Create a bucket in AWS Console.

---

## logo.png Missing

Place `logo.png` inside the project directory.

---

## Upload Failed

Check:

* Internet connection
* AWS permissions
* Bucket access

---

## Delete Failed

Verify that your IAM user has:

```json
s3:DeleteObject
```

permission on the target bucket.

---

# Future Improvements

* Multi-bucket support
* Drag-and-drop uploads
* Upload progress bars
* Folder uploads
* File previews
* Authentication system
* Database integration
* File encryption
* User accounts
* Bucket switching
* File sharing links

---

# requirements.txt

```txt
customtkinter
boto3
pillow
```

---

# Developer

Rudra's Cloud Storage

Built using Python + AWS S3 + CustomTkinter

---

# License

MIT License

You are free to use, modify, and distribute this project.

---

# Disclaimer

This project is provided for educational and development purposes.

Users are responsible for their own AWS costs, permissions, security configurations, and data management.
