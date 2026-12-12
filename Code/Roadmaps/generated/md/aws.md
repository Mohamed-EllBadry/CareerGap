# AWS Roadmap

**Track:** `aws`
**Type:** skill
**Source stats:** 105 content boxes, 49 content edges, 12 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction

AWS (Amazon Web Services) is a cloud computing platform provided by Amazon. It offers on-demand access to computing power, storage, databases, networking, and hundreds of other services over the internet. Companies use AWS to run applications, store data, and…

  - [AWS Documentation](https://docs.aws.amazon.com/)
  - [Introduction of AWS](https://docs.aws.amazon.com/whitepapers/latest/aws-overview/introduction.html)
  - [How to Create an AWS Account](https://grapplingdev.com/tutorials/how-to-create-aws-account)
  - [AWS Tutorial for Beginners](https://www.youtube.com/watch?v=zA8guDqfv40)

- **What is Cloud Computing?**
  - Cloud Computing refers to the delivery of computing services over the internet instead of using local servers. It offers reliable, scalable, and inexpensive cloud computing servic…
  - [Visit the Dedicated Cloud Computing Roadmap](https://roadmap.sh/cloud-computing)
  - [What is Cloud Computing - IBM](https://www.ibm.com/topics/cloud-computing)
  - [Cloud Computing - AWS](https://aws.amazon.com/what-is-cloud-computing/)
- **IaaS vs PaaS vs SaaS**
  - These are the three main cloud service models. IaaS (Infrastructure as a Service) gives you raw compute, storage, and networking, and you manage everything above the OS. PaaS (Pla…
  - [Types of Cloud Computing](https://aws.amazon.com/types-of-cloud-computing/?nc1=h_ls)
  - [IaaS vs PaaS vs SaaS cloud service models](https://youtu.be/9CVBohl6w0Q?si=cEDnXpd1sGkpf0K2)
- **Public vs Private vs Hybrid Cloud**
  - Public cloud refers to infrastructure shared across many customers and operated by a provider like AWS. Private cloud is dedicated infrastructure run by a single organization, eit…
  - [Visit the Dedicated Cloud Computing Roadmap](https://roadmap.sh/cloud-computing)
  - [Types of Cloud Computing](https://www.redhat.com/en/topics/cloud-computing/public-cloud-vs-private-cloud-and-hybrid-cloud)
  - [Selecting the right cloud for workloads](https://docs.aws.amazon.com/whitepapers/latest/public-sector-cloud-transformation/selecting-the-right-cloud-for-workloads-differences-between-public-private-and-hybrid.html)
- **Introduction to AWS**
  - AWS is organized into regions and availability zones around the world, each hosting a range of services. You access AWS through the console, CLI, or SDKs, and most services are bi…
  - [AWS Documentation](https://docs.aws.amazon.com/)
  - [Introduction of AWS](https://docs.aws.amazon.com/whitepapers/latest/aws-overview/introduction.html)
  - [AWS Tutorial for Beginners](https://www.youtube.com/watch?v=zA8guDqfv40)

## 2. EC2

Amazon Elastic Compute Cloud (EC2) is a web service that provides secure, resizable compute capacity in the cloud. It is designed to make web-scale cloud computing easier for developers. EC2’s simple web service interface allows you to obtain and configure ca…

  - [EC2 - User Guide](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html)
  - [Introduction to Amazon EC2](https://www.youtube.com/watch?v=eaicwmnSdCs)

- **Instance Types**
  - EC2 instance types determine the hardware profile of a virtual machine, covering combinations of CPU, memory, storage, and networking capacity. They are grouped into families opti…
  - [AWS EC2 Instance Types](https://aws.amazon.com/ec2/instance-types)
- **CPU Credits** `(layout)`
  - CPU credits apply to burstable instance types in the T family. These instances earn credits when running below their baseline CPU threshold and spend credits when bursting above i…
  - [Burstable Performance Instances and CPU Credits](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-credits-baseline-concepts.html)
- **Storage / Volumes** `(layout)`
  - EC2 instances use EBS (Elastic Block Store) volumes as their primary block storage. EBS volumes persist independently of the instance lifecycle and can be snapshotted for backup.…
  - [Elastic Block Store](https://docs.aws.amazon.com/ebs/latest/userguide/what-is-ebs.html)
- **Keypairs** `(layout)`
  - Key pairs are part of Amazon EC2 and are used to securely log into your instances. A key pair consists of a public key and a private key. Amazon EC2 generates the key pair and giv…
  - [EC2 - Keypairs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-key-pairs.html)
- **Elastic IP** `(layout)`
  - "Elastic IP" in AWS EC2 is a static IPv4 address designed for dynamic cloud computing. An Elastic IP address is associated with your AWS account not a particular instance, and you…
  - [Elastic IP Addresses](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html)

## 3. VPC

Amazon VPC (Virtual Private Cloud) is a service that lets you launch AWS resources in a logically isolated virtual network that you define. It provides advanced security features such as security groups and network access control lists to enable inbound and o…

  - [VPC](https://aws.amazon.com/vpc/)
  - [AWS VPC Beginner to Advanced uses](https://www.youtube.com/watch?v=g2JOHLHh4rI)

- **AWS Global Infrastructure** `(layout)`
  - AWS Global Infrastructure refers to the layout of AWS regions and availability zones around the world. A region is a geographical area, each consisting of two or more availability…
  - [AWS Global Infrastructure](https://aws.amazon.com/about-aws/global-infrastructure/?p=ngi&loc=0)
  - [AWS Regions / Availability Zones](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-regions-availability-zones.html)
- **Shared Responsibility Model** `(layout)`
  - The shared responsibility model defines what AWS secures and what the customer is responsible for. AWS manages the security of the cloud, meaning the physical infrastructure, hard…
  - [Shared Responsibility Model](https://aws.amazon.com/compliance/shared-responsibility-model/)
- **Well Architected Framework** `(layout)`
  - AWS Well-Architected Framework is a set of strategic guidelines provided by Amazon Web Services. It is designed to provide high-performing and resilient systems while maintaining…
  - [AWS Well-Architected](https://aws.amazon.com/architecture/well-architected)
- **CIDR Blocks**
  - "CIDR" stands for Classless Inter-Domain Routing. In AWS VPC, a CIDR block is the IP address block from which private IPv4 addresses and public IPv4 addresses are allocated when y…
  - [cidr.xyz: Interactive CIDR range visualizer](https://cidr.xyz/)
  - [VPC - CIRD Blocks](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-cidr-blocks.html)
- **Subnets** `(layout)`
  - Subnets divide a VPC's IP address range into smaller segments, each tied to a specific availability zone. Resources in a subnet inherit its routing configuration, which determines…
  - [Subnets](https://docs.aws.amazon.com/vpc/latest/userguide/configure-subnets.html)
- **Private Subnet** `(layout)`
  - Private subnets in AWS are isolated network segments within your VPC that do not have direct access to the internet. You can use private subnets to run services and applications t…
  - [Subnets](https://docs.aws.amazon.com/vpc/latest/userguide/configure-subnets.html)
- **Public Subnet** `(layout)`
  - A public subnet has a route to an Internet Gateway, making resources inside it reachable from the internet when they have a public IP. Load balancers and bastion hosts are commonl…
  - [Subnets](https://docs.aws.amazon.com/vpc/latest/userguide/configure-subnets.html)
- **Route Tables** `(layout)`
  - A _Route Table_ in AWS VPC is a set of rules, called routes, that are used to determine where network traffic is directed. Each subnet in your VPC must be associated with a route…
  - [Route Tables](https://docs.aws.amazon.com/quicksight/latest/user/vpc-route-table.html)

## 4. IAM

IAM (Identity and Access Management) controls who can access AWS services and what actions they can perform. It manages users, groups, roles, and the policies attached to them. Every API call made to AWS is authenticated and authorized through IAM.

  - [Over-Permissive IAM: Hands-on Privilege Escalation Exercise](https://ransomleak.com/exercises/over-permissive-iam/)
  - [IAM - User Guide](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html)

- **Security Groups** `(layout)`
  - Security groups act as virtual firewalls for EC2 instances and other resources. They control inbound and outbound traffic using rules based on protocol, port, and source or destin…
  - [Cloud Network Exposure: Hands-on Security Group Exercise](https://ransomleak.com/exercises/cloud-network-exposure/)
  - [Security Groups](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html)
- **Internet Gateway** `(layout)`
  - An Internet Gateway is a horizontally scaled, redundant component that connects a VPC to the internet. Attaching one to a VPC and adding a route in a public subnet's route table e…
  - [Internet Gateway](https://www.cisco.com/c/en/us/products/routers/what-is-a-network-gateway.html)
- **NAT Gateway** `(layout)`
  - A NAT Gateway allows resources in a private subnet to initiate outbound connections to the internet without being directly reachable from it. It is placed in a public subnet and t…
  - [NAT Gateway](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html)
- **Identity-Based**
  - Identity-based policies are attached to IAM identities: users, groups, or roles. They define what actions that identity is allowed to perform across AWS services and resources. Th…
  - [Identity Based Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_identity-vs-resource.html)
- **Policies**
  - IAM policies are JSON documents that define permissions. A policy specifies which actions are allowed or denied on which resources, and under what conditions. Policies are attache…
  - [Permissions and Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction_access-management.html)
- **Resource-Based**
  - Resource-based policies are attached directly to the AWS resources that receive the permissions. The policy then specifies what actions are allowed or denied on that particular re…
  - [Identity Based Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_identity-vs-resource.html)
- **Users / User Groups** `(layout)`
  - IAM users represent individual people or applications that need programmatic or console access to AWS. User groups let you apply the same set of policies to multiple users at once…
  - [IAM - AWS](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html)

## 5. Auto-Scaling

AWS Auto Scaling is a service that automatically scales resources to meet the demands of your applications. It uses policies, health status, and schedules to determine when to add more instances, ensuring that your application always has the right amount of c…

  - [AWS Autoscaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html)

- **AMIs** `(layout)`
  - Amazon Machine Images (AMIs) are pre-configured templates for EC2 instances. When you launch an instance in EC2, you start with an AMI. An AMI includes details such as the operati…
  - [AMIs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/AMIs.html)
- **Launch Templates** `(layout)`
  - "Launch Templates" in AWS Auto Scaling are configurations that an Auto Scaling group uses to launch EC2 instances. They store the configuration information necessary to launch an…
  - [Launch Templates](https://aws.amazon.com/about-aws/whats-new/2017/11/introducing-launch-templates-for-amazon-ec2-instances/)
- **Auto-Scaling Groups** `(layout)`
  - An Auto Scaling group manages a collection of EC2 instances as a unit. You define a minimum, maximum, and desired capacity, and the group maintains that count by launching or term…
  - [Auto Scaling Groups](https://docs.aws.amazon.com/eks/latest/best-practices/cas.html)
- **Scaling Policies** `(layout)`
  - Scaling policies determine when and how an Auto Scaling group changes its capacity. Target tracking policies adjust instance count to keep a metric like CPU utilization at a targe…
  - [AWS Autoscaling Policy](https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html)
- **Elastic Load Balancers** `(layout)`
  - Elastic Load Balancing distributes incoming traffic across multiple EC2 instances or targets. AWS offers three types: Application Load Balancer for HTTP/HTTPS traffic with content…
  - [Elastic Load Balancers](https://aws.amazon.com/elasticloadbalancing/)

## 6. S3

Amazon S3 (Simple Storage Service) is an object storage service offered by Amazon Web Services (AWS). It provides scalable, secure and durable storage on the internet. Designed for storing and retrieving any amount of data from anywhere on the web, it is a ke…

  - [Public S3 Buckets: Hands-on Exercise](https://ransomleak.com/exercises/public-storage-buckets/)
  - [S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html)

- **Instance Profiles** `(layout)`
  - Instance profiles are AWS IAM entities that you can use to grant permissions to applications running on your EC2 instances. They effectively allow your instances to make secure AP…
  - [Instance Profiles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2_instance-profiles.html)
- **Assuming Roles** `(layout)`
  - Assuming a role means temporarily taking on a different set of permissions defined by that role. This is done using the STS AssumeRole API call, which returns short-lived credenti…
  - [Assuming Roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_manage-assume.html)
- **Buckets / Objects**
  - In AWS S3, a "bucket" is a container for data. It is used to store objects. The objects include files or, more technically, any type of data that can be stored in the form of file…
  - [Bucket / Object](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingBucket.html)
- **Bucket / Object Lifecycle** `(layout)`
  - AWS S3 Lifecycle is a feature within the AWS S3 resources that allows users to manage their objects so that they are automatically transferred to different storage classes or expi…
  - [Bucket / Object Lifecycle](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html)
- **Glacier** `(layout)`
  - AWS Glacier is a secure, durable, and extremely low-cost storage service for data archiving and long-term backup. It is designed to reliably store data for as long as you need. It…
  - [AWS Glacier](https://aws.amazon.com/s3/storage-classes/glacier/)

## 7. SES

Amazon Simple Email Service (SES) is a scalable and cost-effective email sending service tailored for marketers, developers, and businesses. It enables users to send notifications, transactional emails, and marketing communications using a highly reliable inf…

  - [SES](https://aws.amazon.com/ses/)

- **DKIM Setup** `(layout)`
  - DKIM (DomainKeys Identified Mail) adds a cryptographic signature to outgoing emails that recipients can verify. Setting up DKIM in SES involves publishing DNS records with a publi…
  - [DKIM](https://dkim.org/)
  - [DKIM - Cloudflare](https://www.cloudflare.com/learning/email-security/dmarc-dkim-spf/)
- **Feedback Handling** `(layout)`
  - SES can receive delivery notifications, bounces, and complaint feedback from recipient mail servers. These events are delivered via SNS or SQS and should be processed to remove in…
  - [Feedbacks](https://aws.amazon.com/ses/faqs)
- **Configuration Sets** `(layout)`
  - Configuration sets in SES are groups of rules applied to outgoing emails. They enable tracking of events like sends, bounces, complaints, and clicks by routing data to CloudWatch,…
  - [SES](https://docs.aws.amazon.com/ses/latest/dg/using-configuration-sets.html)
- **Sender Reputation** `(layout)`
  - Sender reputation in Amazon Web Services (AWS) Simple Email Service (SES) is essentially a measure of your sending practices and how they align with the expectations of ISPs and e…
  - [Sender Reputation](https://aws.amazon.com/blogs/messaging-and-targeting/the-four-pillars-of-email-reputation/)
- **Dedicated IP** `(layout)`
  - "Dedicated IP" in AWS SES (Simple Email Service) refers to a unique IP address that can be used exclusively by a single AWS SES customer for sending emails. When you choose to use…
  - [Dedicated IP](https://docs.aws.amazon.com/ses/latest/dg/dedicated-ip.html)

## 8. Amazon Route 53

Amazon Route 53 is a scalable and highly available Domain Name System (DNS) web service. It translates human-readable domain names into the numerical IP addresses that computers use to connect to each other, while also performing health checks to route traffi…

  - [Route53](https://aws.amazon.com/route53/)

- **Hosted Zones**
  - Route53 routing policies determine how DNS queries are answered when multiple records exist. Simple routing returns a single value. Weighted routing splits traffic across records…
  - [Hosted Zones](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/hosted-zones-working-with.html)
- **Routing Policies**
  - Route53 routing policies determine how DNS queries are answered when multiple records exist. Simple routing returns a single value. Weighted routing splits traffic across records…
  - [Routing Policies](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy.html)
- **Health checks**
  - Route53 health checks monitor the availability of endpoints by sending periodic requests and checking the response. If an endpoint fails its health check, Route53 can stop routing…
  - [Route53 Health Checks](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/welcome-health-checks.html)

## 9. Storage Types

Amazon S3 provides three storage classes: S3 Standard, S3 Intelligent-Tiering, and S3 Glacier. `S3 Standard` is designed for frequently accessed data. It delivers low latency and high throughput. `S3 Intelligent-Tiering` is automated storage class that optimi…

  - [Storage Types](https://aws.amazon.com/s3/storage-classes/)

- **Standard** `(layout)`
  - Amazon S3 Standard storage is designed for general-purpose storage of frequently accessed data. It provides low latency and high throughput, making it suitable for a wide variety…
  - [AWS S3 Standard](https://aws.amazon.com/s3/pricing/)
- **S3-IA** `(layout)`
  - Amazon S3 Infrequent Access (S3 IA) is a storage class in Amazon S3 designed for data that is accessed less frequently, but requires rapid access when needed. S3 IA offers the hig…
  - [AWS S3-IA](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html)

## 10. Cloudwatch

CloudWatch is AWS's monitoring and observability service. It collects metrics, logs, and events from AWS services and custom applications. You use it to set alarms, visualize performance data, and trigger automated responses to operational issues.

  - [Amazon Cloudwatch](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html)

- **Metrics**
  - In Amazon CloudWatch, **metrics** are fundamental concepts that you work with. A metric is the fundamental concept in CloudWatch and represents a time-ordered set of data points t…
  - [CloudWatch Metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/publishingMetrics.html)
- **Events**
  - CloudWatch Events (now part of EventBridge) lets you respond to changes in your AWS environment by routing events to targets like Lambda functions, SQS queues, or SNS topics. You…
  - [Amazon Cloudwatch Events](https://docs.aws.amazon.com/whitepapers/latest/introduction-devops-aws/cloudwatch-events.html)
- **Logs**
  - AWS CloudWatch Logs service allows you to monitor, store, and access your log files from Amazon Elastic Compute Cloud (Amazon EC2) instances, AWS CloudTrail, and other sources. It…
  - [Amazon Cloudwatch Logs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/WhatIsCloudWatchLogs.html)

## 11. RDS

RDS (Relational Database Service) is a managed service for running relational databases on AWS. It supports engines including MySQL, PostgreSQL, MariaDB, Oracle, SQL Server, and Amazon Aurora. RDS handles provisioning, patching, backups, and failover, so you…

  - [Amazon RDS](https://aws.amazon.com/rds/)

- **General Purpose**
  - General Purpose SSD storage in RDS uses gp2 or gp3 volumes and is suitable for most database workloads. gp3 lets you provision IOPS and throughput independently from storage size,…
  - [General Purpose Storage](https://aws.amazon.com/ebs/general-purpose/)
- **DB Instances** `(layout)`
  - The term "DB Instance" is used within the context of Amazon's Relational Database Service (RDS). A DB Instance is essentially an isolated database environment in the cloud, run wi…
  - [DB Instances - RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.DBInstance.html)
- **Provisioned IOPS**
  - "Provisioned IOPS" is a storage option available in Amazon Web Services' (AWS) Elastic Block Store (EBS). This option is designed to deliver fast, predictable, and consistent I/O…
  - [Provisioned IOPS](https://docs.aws.amazon.com/ebs/latest/userguide/provisioned-iops.html)
- **Storage Types** `(layout)`
  - RDS supports three storage types. General Purpose SSD (gp2/gp3) is the default for most workloads, balancing cost and performance. Provisioned IOPS SSD is designed for I/O-intensi…
  - [RDS Storage Types](https://aws.amazon.com/rds/instance-types/)
- **Magnetic**
  - "Magnetic" in AWS refers to Magnetic storage, also known as Amazon EBS (Elastic Block Store) Magnetic volumes. These storage types are designed for workloads where data is accesse…
  - [Magnetic Storage](https://aws.amazon.com/ebs/previous-generation/)
- **Backup / Restore** `(layout)`
  - RDS performs automated backups of the database and transaction logs within a configurable retention window of up to 35 days. You can restore to any point in time within that windo…
  - [Backup & Restore - RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_CommonTasks.BackupRestore.html)

## 12. DynamoDB

Amazon DynamoDB is a fully managed NoSQL database solution that provides fast and predictable performance with seamless scalability. It is a key-value and document database that delivers single-digit millisecond performance at any scale. DynamoDB can handle m…

  - [Amazon DynamoDB](https://aws.amazon.com/dynamodb/)

- **Tables / Items / Attributes**
  - In Amazon DynamoDB, tables are a collection of items. An item is a group of attributes that is identified by a primary key. Items are similar to rows or records in other database…
  - [Amazon DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithItems.html)
- **Primary Keys / Secondary Indexes**
  - Every DynamoDB table requires a primary key, which uniquely identifies each item. A simple primary key uses just a partition key; a composite primary key uses a partition key and…
  - [Primary Keys / Secondary Indexes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SecondaryIndexes.html)
- **Data Modeling**
  - Data modeling in DynamoDB requires a different approach than relational databases. Because DynamoDB does not support joins, related data is often stored together in a single table…
  - [Data Modeling](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/data-modeling.html)
- **Capacity Settings**
  - DynamoDB offers two capacity modes. Provisioned mode requires you to specify read and write capacity units in advance, and you can enable Auto Scaling to adjust them automatically…
  - [Capacity Settings](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/capacity-mode.html)
- **Limits**
  - DynamoDB has several limits to be aware of. Item size is capped at 400KB. A single partition can handle up to 3,000 read capacity units or 1,000 write capacity units per second. Q…
  - [Limit Settings](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html)
- **DynamoDB Local**
  - DynamoDB Local is a downloadable version of Amazon DynamoDB that lets you write and test applications without accessing the real AWS services. It mimics the actual DynamoDB servic…
  - [DynamoDB Local](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DynamoDBLocal.html)

## 13. Cloudfront

CloudFront is AWS's content delivery network (CDN). It caches content at edge locations around the world, reducing latency for end users by serving requests from the location closest to them. CloudFront works with S3, EC2, load balancers, and custom origins.

  - [Amazon Cloudfront](https://aws.amazon.com/cloudfront/)

- **Distributions**
  - A CloudFront distribution is the configuration that defines how content is delivered. It specifies the origin (where CloudFront fetches content), cache behaviors, supported protoc…
  - [Cloudfront Distribution](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-working-with.html)
- **Policies**
  - CloudFront policies control what gets cached and how. Cache policies define which headers, cookies, and query strings CloudFront includes in the cache key and forwards to the orig…
  - [Cloudfront IAM](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/security-iam.html)
- **Invalidations**
  - `Invalidations` in AWS CloudFront is a concept where you remove files (objects) from CloudFront cache before it hits the expiration period. AWS CloudFront, like any other CDN, sto…
  - [Invalidations Cloudfront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Invalidation.html)

## 14. ElastiCache

ElastiCache is a managed in-memory caching service that supports Redis and Memcached. It is used to reduce database load and improve response times by storing frequently accessed data in memory. ElastiCache handles provisioning, patching, and failure detectio…

  - [Amazon ElastiCache](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/WhatIs.html)

- **Quotas**
  - AWS ElastiCache quotas define the limit on the maximum number of clusters, nodes, parameter groups, and subnet groups you can create in an AWS account. These quotas vary by region…
  - [Amazon ElastiCache Quotas](https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/quota-limits.html)
- **Clusters / ECS Container Agents** `(layout)`
  - In AWS, an ECS **Cluster** is a logical grouping of tasks or services. If you run tasks or create services, you do it inside a cluster, so it's a vital building block of the Amazo…
  - [Clusters](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/clusters.html)
  - [ECS Container Agents](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-agent-config.html)
- **Tasks** `(layout)`
  - Tasks in Amazon ECS are the instantiation of a task definition within a cluster. They can be thought of as the running instance of the definition, the same way an object is an ins…
  - [Tasks in ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_definitions.html)

## 15. ECR

AWS Elastic Container Registry (ECR) is a fully-managed Docker container registry that makes it easy for developers to store, manage, and deploy Docker container images. ECR eliminates the need to operate your own container repositories or worry about scaling…

  - [AWS Elastic Container Registry (ECR)](https://aws.amazon.com/ecr/)
  - [Concepts of Amazon ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/concept-and-components.html)

- **Streams** `(layout)`
  - DynamoDB Streams captures a time-ordered sequence of item-level changes in a table. Each stream record contains information about what changed, including the old and new item stat…
  - [Streams](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.Lambda.html)
- **Backup / Restore** `(layout)`
  - DynamoDB supports on-demand backups that create full snapshots of a table at any point in time, stored without affecting table performance. Point-in-time recovery (PITR) lets you…
  - [Backup & Restore](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Backup-and-Restore.html)

## 16. ECS

ECS (Elastic Container Service) is AWS's container orchestration service. It runs Docker containers on a cluster of EC2 instances or on Fargate without managing servers. ECS handles scheduling, scaling, and integrating containers with other AWS services.

  - [Amazon Elastic Container Service (ECS)](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/Welcome.html)

- **Services** `(layout)`
  - AWS ECS Services are defined as a set of part or all of your task definitions that run and maintain a specified number of instances of a task definition simultaneously in an Amazo…
  - [Services in ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs_services.html)

## 17. EKS

EKS (Elastic Kubernetes Service) is a managed Kubernetes service that runs the Kubernetes control plane on AWS. It handles upgrades, patching, and high availability of the control plane, while you manage the worker nodes or use Fargate for serverless pods. EK…

  - [Amazon Elastic Kubernetes Service (EKS)](https://aws.amazon.com/eks/)
  - [Concepts of Amazon EKS](https://docs.aws.amazon.com/eks/)

- **Layers** `(layout)`
  - Lambda layers are archives containing libraries, dependencies, or custom runtimes that can be shared across multiple functions. Instead of bundling dependencies in each deployment…
  - [AWS Lambda Layers](https://docs.aws.amazon.com/lambda/latest/dg/chapter-layers.html)
  - [Create and Use Lambda Layers](https://www.youtube.com/watch?v=jyuZDkiHe2Q)

## 18. Lambda

Lambda is AWS's serverless compute service. You upload a function, configure a trigger, and AWS runs the code in response to events without provisioning or managing servers. You pay only for the compute time consumed during execution.

  - [AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html)

- **Creating / Invoking Functions**
  - A Lambda function is created by uploading code and specifying a runtime, handler, and execution role. Functions can be invoked synchronously (waiting for a response), asynchronous…
  - [Create Your First Lambda Function](https://docs.aws.amazon.com/lambda/latest/dg/getting-started.html)
  - [First AWS Lambda Function](https://www.youtube.com/watch?v=e1tkFsFOBHA)
- **Custom Runtimes**
  - Lambda provides managed runtimes for languages like Python, Node.js, Java, and Go. For unsupported languages or custom configurations, you can provide a custom runtime using the L…
  - [AWS Lambda Runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html)
- **Versioning / Aliases**
  - Lambda supports versioning, which lets you publish immutable snapshots of a function. Each version has its own ARN and configuration. Aliases are named pointers to specific versio…
  - [AWS Lambda Versioning](https://docs.aws.amazon.com/lambda/latest/dg/configuration-aliases.html)
- **Event Bridge / Scheduled Execution**
  - EventBridge (formerly CloudWatch Events) is a serverless event bus that connects Lambda to AWS services and custom applications. You can configure rules to invoke Lambda functions…
  - [Amazon EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-what-is.html)
- **Launch Config / Autoscaling Groups** `(layout)`
  - `Launch Configuration` is a template that an Auto Scaling group uses to launch EC2 instances. When you create a launch configuration, you specify information for the instances suc…
  - [Launch Config in EC2](https://docs.aws.amazon.com/autoscaling/ec2/userguide/launch-configurations.html)
- **Cold Start and Limitations**
  - A cold start happens when Lambda initializes a new execution environment for a function that has not been run recently. During initialization, the runtime and your code are loaded…
  - [AWS Cold Start and Limitations](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html)
- **Fargate** `(layout)`
  - Fargate is a technology used for the deployment of containers in Amazon's Elastic Container Service (ECS). This technology completely removes the need to manage the EC2 instances…
  - [Amazon Fargate](https://aws.amazon.com/fargate/)
- **Lambda Edge**
  - Lambda Edge is a feature of AWS Lambda that allows you to run coding functions at AWS edge locations, closest to your customers. This can result in lower latency response times an…
  - [AWS Lambda Edge](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/lambda-at-the-edge.html)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Other side boxes

- **User Data Scripts**
  - "User Data Scripts" in EC2 instances are used to perform common automated configuration tasks and even run scripts after the instance starts. These scripts run as the root user, a…
- **Purchasing Options**
  - EC2 offers several purchasing models to balance cost and flexibility. On-Demand instances are billed per second with no commitment. Reserved Instances offer significant discounts…
- **Roles**
  - IAM Roles in AWS are a form of secure access control that do not directly associate with specific users or groups. Instead, trusted entities such as AWS users, applications or ser…
- **API Gateway**
  - API Gateway is a fully managed service for creating, deploying, and securing APIs at scale. It supports REST, HTTP, and WebSocket APIs and integrates directly with Lambda, making…

### Step 4 - Serverless

- **Sandbox / Sending Limits**
  - In AWS SES, when your account is in the sandbox (default mode for all new accounts), you can only send emails to verified email addresses and the maximum send rate is 1 email per…
- **Identity Verification**
  - Amazon Simple Email Service (SES) requires users to verify their identities to ensure they own the email addresses or domains they plan to use as 'From', 'Source', 'Sender', or 'R…

## Checklists

### Step 1 - Essentials

- [ ] **IAM - Access Control**
- [ ] **VPC - Network Layer**
- [ ] **EC2 - Compute**

### Step 2 - Learn these next

- [ ] **S3 - Storage**
- [ ] **SES - Emails**
- [ ] **Route53 - DNS**
- [ ] **Cloudwatch - Monitoring**
- [ ] **Cloudfront - CDN**

### Step 3 - Pick these after

- [ ] **RDS - Managed Database**
- [ ] **DynamoDB - NoSQL Storage**
- [ ] **ElastiCache - Redis/Memcached**
- [ ] **ECS - Containers**
- [ ] **EKS - Kubernetes**

### Step 4 - Serverless

- [ ] **Lambda**
- [ ] **ECS Fargate**
