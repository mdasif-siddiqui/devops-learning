1. What is Amazon RDS?
   Amazon RDS is an AWS service for running relational databases such as PostgreSQL. AWS manages the underlying infrastructure and provides tools for maintenance, backups, and failover. Your team still manages the database schema, users, and queries. docs.aws.amazon.com
2. Why would a company use RDS instead of installing PostgreSQL on EC2?
   RDS reduces the work of running a database. On EC2, the team sets up PostgreSQL, patches the operating system, and builds its own backup and failover processes. With RDS, AWS handles much of that work. EC2 gives the team more control if it needs a custom PostgreSQL build or OS-level access. docs.aws.amazon.com
3. What is an RDS endpoint?
   An RDS endpoint is the DNS hostname an application uses to reach the database. For your Day 13 setup, Rails would connect to that hostname on port 5432 and specify devopsdb as the database name. Using the hostname allows RDS to change the underlying IP address during failover. docs.aws.amazon.com
4. Why should a production database usually be in a private subnet?
   A private subnet with RDS public access disabled keeps the database out of direct reach from the public internet. The application can still connect over the VPC network, and a security group controls which sources can reach the database port. docs.aws.amazon.com
5. What is the difference between Multi-AZ and a read replica?
   A Multi-AZ DB instance has a standby in another Availability Zone for automatic failover. A read replica has its own endpoint and serves read traffic, such as reporting queries. PostgreSQL read replicas copy changes asynchronously, so their results can lag behind the primary. docs.aws.amazon.com
6. What is a database snapshot?
   A snapshot is a backup of the database at a particular point in time. For example, I’d take a manual snapshot before a major schema migration. If I needed the earlier data, I could restore that snapshot to a new RDS instance. Amazon Relational Database Service
7. How does automated backup help a company?
   RDS keeps scheduled backups and transaction logs so the company can restore the database to a chosen time within its retention window. For example, with seven days of retention, the team could recover data from just before someone accidentally deleted records yesterday. docs.aws.amazon.com
8. What happens when the primary database fails in a Multi-AZ deployment?
   In a Multi-AZ DB instance deployment, RDS automatically promotes the standby and updates the database endpoint’s DNS record to point to it. Existing connections can drop during the switch, so the application needs to reconnect using the same hostname. Amazon Relational Database Service
9. How would you connect an EC2 application to RDS?
   I’d put EC2 and RDS in the same VPC and configure the RDS security group to allow inbound TCP 5432 from the EC2 application’s security group. Then I’d configure Rails with the RDS hostname, port, database name, and application credentials, and test the connection from EC2. docs.aws.amazon.com
10. How would you investigate a slow PostgreSQL database?
    I’d start with a slow request and its timestamp, then check CloudWatch for changes in CPU, connections, memory, or storage latency around that time. In PostgreSQL, I’d look for long-running or blocked queries with pg_stat_activity and use EXPLAIN to inspect the plan for a slow query. That helps narrow down whether the slowdown comes from resource pressure, lock contention, or an inefficient query. docs.aws.amazon.com
