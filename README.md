# AWS Project 06 — 3-Tier App: EC2 + RDS + Flask

## What I built
Deployed a Flask web app on EC2 (public subnet) that queries a 
MySQL database on RDS (private subnet), demonstrating subnet 
isolation and security group access control inside a custom VPC.

## Architecture
- **EC2 (public subnet 10.0.0.0/20):** Flask web server, internet-facing on port 5000
- **RDS MySQL (private subnet 10.0.128.0/20):** database tier, no internet access
- **VPC:** both resources in the same custom VPC (10.0.0.0/16, ap-south-1)
- **DB subnet group:** p6-db-subnet-group (private subnets, ap-south-1a + ap-south-1b)

## How to deploy
1. Create a custom VPC with public and private subnets
2. Launch EC2 (Amazon Linux 2023, t3.micro) in the public subnet — auto-assign public IP must be enabled AFTER selecting the subnet
3. Create a DB subnet group using private subnets across 2 AZs
4. Launch RDS MySQL (free tier, single-AZ) — Standard create, public access: No, attach the DB subnet group
5. EC2 SG: allow port 22 (SSH) and port 5000 (Flask) inbound
6. RDS SG: allow port 3306 inbound from EC2 SG (SG-to-SG reference)
7. SSH into EC2, install pymysql (`pip3 install pymysql`), deploy app.py
8. Visit `http://<EC2-public-IP>:5000`

## What I learned
- **RDS:** subnet groups, Standard vs Easy create, private placement, single-AZ vs Multi-AZ trade-offs
- **Security groups:** SG-to-SG references instead of IP-based rules — allows dynamic scaling without IP management
- **Stateful firewalls:** return traffic is automatic; only inbound rules needed on the receiver
- **Public vs private subnets:** EC2 needs internet access (public); RDS only needs to talk to EC2 (private)
- **VPC routing:** all instances in the same VPC communicate via private IP by default — no internet needed

## What tripped me up
- Security Group concepts — understanding that rules live on the shell (SG), not on each instance, and that SG-to-SG references replace IP-based rules
- Auto-assign public IP reset when selecting the subnet — had to re-launch the instance
- MySQL client not available on Amazon Linux 2023 — used pymysql (Python library) instead
- Public IP changes on every instance stop/start — use Elastic IP in production

## Sample output
> P6 Three-Tier App  
> EC2 ✓ | RDS ✓  
> Database version: 8.4.8

![alt text](image.png)

## Stack
- AWS EC2 (Amazon Linux 2023, t3.micro, ap-south-1)
- AWS RDS MySQL 8.4.8 (free tier, single-AZ)
- Python 3 / Flask / pymysql
- Custom VPC (10.0.0.0/16)

## Screenshots
<!-- Add screenshots here -->

## Cert relevance
SAA-C03 — EC2 (subnets, security groups, public IP assignment), 
RDS (subnet groups, Multi-AZ, private placement, encryption at rest), 
VPC (public/private subnet design, SG vs NACL), 
Security Groups (stateful behaviour, SG-to-SG references)