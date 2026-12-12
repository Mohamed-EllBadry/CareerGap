# Cloud Computing

**Track:** `cloud-computing`
**Type:** skill
**Source stats:** 118 content boxes, 74 content edges, 12 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction

Cloud computing is the delivery of computing resources over the internet, including servers, storage, databases, networking, and software, provided on demand by third-party providers. Instead of owning and maintaining physical hardware, you rent what you need…

  - [What is Cloud Computing - IBM](https://www.ibm.com/topics/cloud-computing)
  - [Cloud Computing - AWS](https://aws.amazon.com/what-is-cloud-computing/)
  - [What is Cloud Computing?](https://www.youtube.com/watch?v=mxT233EdY5c)
  - [Cloud Computing Full Course | Cloud Computing Tutorial For Beginners](https://www.youtube.com/watch?v=EN4fEbcFZ_E&list=PLEiEAq2VkUUIJ3o1tehvtux0_Ynf42CBN&index=2&t=10049s)

- **Workload** `(layout)`
  - A workload is any application, service, or process running on cloud infrastructure. The term is used to describe what you are running without specifying how: a web application, a…
  - [What are Cloud Workloads?](https://www.hpe.com/int/en/what-is/cloud-workloads.html)
  - [Cloud Workloads: Types, Common Tasks, and Security Best Practices](https://www.aquasec.com/cloud-native-academy/cspm/cloud-workload/)

## 2. Cloud Deployment Models

Cloud deployment models represent the specific environment where cloud resources, such as servers, storage, and networking, are hosted and made accessible to users. These models define who owns the infrastructure, how it is managed, and the level of control a…

  - [Types of Cloud Computing](https://www.redhat.com/en/topics/cloud-computing/public-cloud-vs-private-cloud-and-hybrid-cloud)
  - [Selecting the right cloud for workloads](https://docs.aws.amazon.com/whitepapers/latest/public-sector-cloud-transformation/selecting-the-right-cloud-for-workloads-differences-between-public-private-and-hybrid.html)
  - [Public, Private & Hybrid cloud deployment models](https://www.youtube.com/watch?v=XlNR7myQydI)

- **Public Cloud**
  - A public cloud is infrastructure owned and operated by a third-party provider and shared across multiple customers. AWS, GCP, and Azure are public clouds. Resources are provisione…
  - [What is a public cloud?](https://azure.microsoft.com/en-us/resources/cloud-computing-dictionary/what-is-a-public-cloud)
  - [What is a public cloud?](https://www.ibm.com/think/topics/public-cloud)
  - [Public Cloud Explained](https://www.youtube.com/watch?v=KaCyfQ7luVY)
- **Private Cloud**
  - A private cloud is infrastructure dedicated to a single organization, either hosted on-premises or in a colocation facility. It offers more control over hardware, network configur…
  - [What is a Private Cloud?](https://aws.amazon.com/what-is/private-cloud/)
  - [What is a Private Cloud? Private vs. Public Cloud](https://www.youtube.com/watch?v=DIeTEFtg-Zw)
- **Endpoint** `(layout)`
  - An endpoint is a URL or network address where a service can be reached. Cloud services expose endpoints for APIs, storage buckets, databases, and load balancers. Endpoints can be…
  - [Cloud Endpoints documentation - GCP](https://docs.cloud.google.com/endpoints/docs)
  - [What is Cloud Endpoint…?](https://medium.com/@abhishekjrajput71/what-is-cloud-endpoint-ddd9bab01140)
  - [Cloud Endpoints](https://www.youtube.com/watch?v=ZN81DZqS28U)
- **SLA** `(layout)`
  - An SLA (Service Level Agreement) is a contract between a cloud provider and a customer that defines the expected level of service, typically expressed as an uptime percentage. AWS…
  - [What is SLA (Service Level Agreement)?](https://aws.amazon.com/what-is/service-level-agreement/)
  - [What is a Cloud SLA?](https://www.digitalocean.com/resources/articles/cloud-sla)
  - [What is a Service-Level Agreement (SLA)?](https://www.youtube.com/watch?v=V-ypx6Rmu_k)
- **Hybrid Cloud**
  - A hybrid cloud connects private and public cloud environments, allowing workloads to move between them. A common pattern is running sensitive or latency-critical workloads on-prem…
  - [What is a Hybrid Cloud?](https://cloud.google.com/learn/what-is-hybrid-cloud)
  - [What is Hybrid cloud?](https://www.youtube.com/watch?v=3kGFBBy3Lyg)
- **Multi-Cloud**
  - Multi-cloud means using services from more than one cloud provider simultaneously. Organizations adopt multi-cloud to avoid vendor lock-in, meet data residency requirements in reg…
  - [What is multicloud?](https://cloud.google.com/learn/what-is-multicloud?hl=en)
  - [What is Multicloud? How Do You Manage It?](https://www.youtube.com/watch?v=AjtdZ3gFRjU)

## 3. Cloud Service Models

Cloud service models are standardized frameworks that define the different ways computing resources, applications, and infrastructure are delivered to users over the internet. These models—primarily Infrastructure as a Service (IaaS), Platform as a Service (P…

  - [PaaS versus IaaS versus SaaS versus CaaS: How are they different?](https://cloud.google.com/learn/paas-vs-iaas-vs-saas?hl=en)
  - [IaaS vs PaaS vs SaaS cloud service models](https://youtu.be/9CVBohl6w0Q?si=cEDnXpd1sGkpf0K2)
  - [Cloud Computing Services Models - IaaS PaaS SaaS Explained](https://www.youtube.com/watch?v=36zducUX16w)

- **SaaS**
  - SaaS (Software as a Service) delivers fully managed applications over the internet. The provider handles everything: infrastructure, runtime, application code, and updates. Users…
  - [Software as a Service?](https://azure.microsoft.com/en-us/resources/cloud-computing-dictionary/what-is-saas)
  - [What is SaaS?](https://www.youtube.com/watch?v=UEHdYNXiIUU)
- **DaaS** `(layout)`
  - DaaS (Desktop as a Service) delivers a virtual desktop environment from the cloud to any device with a browser or thin client. The provider hosts and manages the underlying infras…
  - [What is desktop as a service (DaaS)?](https://www.ibm.com/think/topics/desktop-as-a-service)
  - [Introduction to Desktop-as-a-Service | Desktop as a Service (DaaS) | Examples & Advantages](https://www.youtube.com/watch?v=5Em7GEso1x0https://www.youtube.com/watch?v=C4U9woDXKWY)
- **IaaS** `(layout)`
  - IaaS (Infrastructure as a Service) gives you raw computing resources over the internet: virtual machines, storage, and networking, without the overhead of managing physical hardwa…
  - [What is IaaS?](https://azure.microsoft.com/en-gb/resources/cloud-computing-dictionary/what-is-iaas)
  - [IaaS Explained](https://www.youtube.com/watch?v=XRdmfo4M_YA)
- **PaaS**
  - PaaS (Platform as a Service) provides a managed environment for deploying and running applications, abstracting away the underlying infrastructure. You bring your code; the platfo…
  - [What is PaaS?](https://azure.microsoft.com/en-us/resources/cloud-computing-dictionary/what-is-paas)
  - [PaaS Explained](https://www.youtube.com/watch?v=QAbqJzd0PEE)
- **FaaS** `(layout)`
  - FaaS (Function as a Service) lets you deploy individual functions that run in response to events, with no server management. The provider handles all infrastructure, scaling to ze…
  - [What is function as a service (FaaS)?](https://www.ibm.com/think/topics/faas)
  - [What is FaaS (Functions as a Service)?](https://www.youtube.com/watch?v=EOIja7yFScs)

## 4. Provider Landscape

The provider landscape refers to the ecosystem of companies that supply infrastructure, platforms, and software services over the internet. These organizations, often called Cloud Service Providers (CSPs), manage large-scale data centers and physical hardware…

  - [Cloud Service Provider](https://www.techtarget.com/searchitchannel/definition/cloud-service-provider-cloud-provider)
  - [What are Cloud Providers?](https://www.redhat.com/en/topics/cloud-computing/what-are-cloud-providers)
  - [Cloud Providers Compared: A Comprehensive Guide to AWS, Azure, and GCP](https://www.youtube.com/watch?v=4AVQchL9tTo)

- **Regional Cloud**
  - Regional cloud providers operate in specific geographies and are often chosen for data residency, latency, or cost reasons. Examples include Hetzner and OVH in Europe, and UpCloud…
  - [Hetzner](https://www.hetzner.com/)
  - [OVH](https://www.ovhcloud.com/en/)
  - [Sovereign, Open and Built for Safe AI Agents](https://blogs.nvidia.com/blog/cloud-partners-europe-sovereign-safety-open-agents/)
- **Developer-Focused**
  - Developer-focused cloud providers simplify deployment and operations for smaller teams and individual developers. DigitalOcean, Render, and Fly fall into this category. They offer…
  - [DigitalOcean](https://www.digitalocean.com/)
  - [Render](https://render.com/)
  - [FlyCloud](https://flycloud.io/en/)
- **Hyperscalers**
  - Hyperscalers are cloud providers that operate at massive global scale, with data centers in dozens of regions and hundreds of services covering compute, storage, networking, AI, d…
  - [What is a Hyperscaler Cloud? Top Features and Examples](https://www.digitalocean.com/resources/articles/hyperscaler-cloud)
  - [What Is a Hyperscale Cloud?](https://www.oracle.com/es/cloud/hyperscaler-cloud/)
- **Managed Kubernetes**
  - Some providers specialize in managed Kubernetes as their primary product, targeting teams that want Kubernetes without the complexity of running it on a hyperscaler. Civo and Vult…
  - [Civo](https://www.civo.com/)
  - [Vultr](https://www.vultr.com/pricing/)
- **Provider Lock-In**
  - Provider lock-in occurs when an application becomes so dependent on a specific cloud provider's proprietary services that migrating to another provider is costly or technically di…
  - [What is vendor lock-in? | Vendor lock-in and cloud computing](https://www.cloudflare.com/learning/cloud/what-is-vendor-lock-in/)
  - [What Is Cloud Vendor Lock-In (And How To Break Free)?](https://cast.ai/blog/vendor-lock-in-and-how-to-break-free/)

## 5. Data Centers

Data centers are physical facilities that house a centralized collection of servers, networking equipment, and storage systems used to process, store, and distribute massive amounts of data. These buildings provide the necessary infrastructure, such as redund…

  - [What is a data center?](https://www.ibm.com/think/topics/data-centers)
  - [What is a Data Center?](https://www.youtube.com/watch?v=Amow8BJm5Go)
  - [How Data Centers Actually Work](https://www.youtube.com/watch?v=cTwvUqLNQrM)
  - [What is Data Center Infrastructure? – Data Center Fundamentals](https://www.youtube.com/watch?v=FD5cf7uZDhg)

- **Network Topology**
  - A data center's internal network connects thousands of servers and must handle massive volumes of east-west traffic (between servers) in addition to north-south traffic (between s…
  - [What is network topology?](https://www.ibm.com/think/topics/network-topology)
  - [Network Topology overview](https://docs.cloud.google.com/network-intelligence-center/docs/network-topology/concepts/overview)
  - [A Guide to Simple Two-Tier, Three-Tier, and Spine-Leaf Designs](https://learningnetwork.cisco.com/s/question/0D56e0000EBtd2dCQB/a-guide-to-simple-twotier-threetier-and-spineleaf-designs)
  - +1 more
- **Upstream Connectivity**
  - Upstream connectivity is how a data center connects to the public internet. Providers maintain multiple redundant fiber connections to upstream ISPs and peer directly with other n…
  - [What is BGP? | BGP routing explained](https://www.cloudflare.com/en-gb/learning/security/glossary/what-is-bgp/)
  - [What is an Internet exchange point? | How do IXPs work?](https://www.cloudflare.com/learning/cdn/glossary/internet-exchange-point-ixp/)
  - [Multicloud Connectivity: A Guide](https://www.oracle.com/es/cloud/multicloud/multicloud-connectivity/)
  - +1 more
- **Racks, Pods, & Aisles**
  - Servers are housed in vertical metal frames called racks. Racks are grouped into pods, a logical unit of co-located racks managed together for power, cooling, and network purposes…
  - [What are Rack Servers?](https://www.hpe.com/int/en/what-is/rack-servers.html)
  - [What is a Rack server](https://www.lenovo.com/us/en/glossary/rack-server/?orgRef=https%253A%252F%252Fwww.google.com%252F&srsltid=AYCX9vI3iMUVq5KP3KeiWCUY0c1P47wnRkto4EXxMyozhwGhOmPFZODV)
  - [What Is a Pod? What Is a Cluster?](https://blogs.nvidia.com/blog/what-is-a-cluster-pod/)
  - +1 more
- **Power & Cooling**
  - Data centers consume enormous amounts of electricity and generate significant heat. Power is delivered through redundant feeds, uninterruptible power supplies (UPS), and diesel ge…
  - [How Data Centers Work: Power, Cooling, and Infrastructure Explained](https://mepacademy.com/how-data-centers-work-power-cooling-and-infrastructure-explained/)
  - [Energy consumption in data centers: air versus liquid cooling](https://www.eaton.com/us/en-us/markets/data-centers/data-center-cooling/efficiency/energy-consumption-in-data-centers-air-versus-liquid-cooling.html)
  - [Key Data Center Cooling Metrics](https://coolsimsoftware.com/articles/key-data-center-cooling-metrics/)
  - +1 more
- **Lights-Out Operations**
  - A lights-out data center is designed to operate without on-site staff. Hardware is monitored, managed, and in many cases repaired remotely through out-of-band management interface…
  - [What is a lights out data center?](https://www.datacenterdynamics.com/en/analysis/what-lights-out-data-center/)
  - [The road to automation: Exploring lights-out data centers](https://www.techtarget.com/it-infrastructure/tip/The-road-to-automation-Exploring-lights-out-data-centers)
  - [The Future of Data Centers: Overcoming the Challenges of Lights-Out Operations](https://zpesystems.com/the-future-of-data-centers-overcoming-the-challenges-of-lights-out-operations/)
  - +1 more

## 6. Virtual Machines

A virtual machine is a software-based emulation of a physical computer that runs an operating system and applications just like a dedicated hardware device. By using a hypervisor to partition the resources of a single physical server—such as CPU, memory, and…

  - [What is a Virtual Machine and how does it work?](https://azure.microsoft.com/en-gb/resources/cloud-computing-dictionary/what-is-a-virtual-machine)
  - [Types of Virtual Machines: VM Options for Cloud Computing](https://www.digitalocean.com/resources/articles/types-of-virtual-machines)
  - [Virtualization Explained](https://www.youtube.com/watch?v=UBVVq-xz5i0)

- **Hypervisors**
  - A hypervisor is the software layer that makes virtualization possible. It sits between the physical hardware and the virtual machines running on top of it, allocating CPU, memory,…
  - [What is a hypervisor?](https://aws.amazon.com/what-is/hypervisor/)
  - [What is a Hypervisor?](https://www.youtube.com/watch?v=LMAEbB2a50M)
- **VM Migration, Live Migration**
  - VM migration moves a virtual machine from one physical host to another. Standard migration requires the VM to be powered off, causing downtime. Live migration transfers the VM's m…
  - [VM migration process - GCP](https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/discover/lifecycle)
  - [Best Practices for Successful Virtual Machine Migration](https://www.scalecomputing.com/best-practices-for-virtual-machine-migration)
  - [What is live migration?](https://www.redhat.com/en/topics/virtualization/what-is-live-migration)
  - +1 more

## 7. Containers

Containers are lightweight, standalone, and executable software packages that include everything needed to run an application, such as code, runtime, system tools, libraries, and settings. They ensure that software runs reliably and consistently regardless of…

  - [What are Cloud Containers?](https://aws.amazon.com/what-is/cloud-containers/)
  - [What is a Container?](https://www.docker.com/resources/what-container/)
  - [What are Containers?](https://www.youtube.com/playlist?list=PLawsLZMfND4nz-WDBZIj8-nbzGFD4S9oz)

- **Docker**
  - Docker is the most widely used container platform. It provides a CLI and daemon for building container images, running containers, and managing their lifecycle on a single host. A…
  - [Visit the Dedicated Docker Roadmap](https://roadmap.sh/docker)
  - [DevOps with Docker](https://courses.mooc.fi/org/uh-cs/courses/devops-with-docker)
  - [Docker Docs](https://docs.docker.com/)
  - +2 more
- **VMs vs Containers**
  - Virtual machines virtualize hardware, giving each VM its own OS kernel, which provides strong isolation but comes with significant overhead in memory and startup time. Containers…
  - [Containers vs. VMs: Why not both?](https://www.redhat.com/en/topics/containers/containers-vs-vms)
  - [Containers vs. virtual machines](https://www.atlassian.com/microservices/cloud-computing/containers-vs-vms)
  - [Containers vs VMs: What's the difference?](https://www.youtube.com/watch?v=cjXI-yxqGTI)
  - +1 more

## 8. Databases

Databases in the cloud are available as managed services, where the provider handles provisioning, patching, backups, replication, and failover. This removes the operational burden of running database software on EC2 instances or bare metal, though it reduces…

  - [What is a cloud database?](https://www.ibm.com/think/topics/cloud-database)
  - [Cloud databases explained: benefits, challenges, and best practices](https://www.thoughtspot.com/data-trends/data-storage/cloud-databases)
  - [What are Cloud Databases?](https://www.youtube.com/watch?v=RUa0GTgYrXc)
  - [What is DBaaS? Should you use it?](https://www.youtube.com/watch?v=qfiOVB3yMHQ)

- **Managed Relational DBs**
  - Managed relational databases provide SQL-compatible storage with ACID guarantees, automatic backups, and multi-AZ failover, without requiring manual database administration. AWS R…
  - [AWS Databases](https://aws.amazon.com/products/databases/)
  - [Google Cloud databases](https://cloud.google.com/products/databases?gclsrc=aw.ds&gad_source=1&gad_campaignid=23592443192&gclid=CjwKCAjwi-zWBhAdEiwAqlRf-JHRLAUU6HQNYLoxGkjGP9X7Jcpoc-MoWel8LtxUGg9C64G0eG5REhoCf0gQAvD_BwE&hl=en)
  - [Azure databases](https://azure.microsoft.com/en-us/products/category/databases)
- **NoSQL Databases**
  - NoSQL databases store data in formats other than relational tables: key-value pairs, documents, wide columns, or graphs. They are designed for horizontal scalability and flexible…
  - [Types of NoSQL Databases: How to Choose the Right One](https://roadmap.sh/backend/types-of-nosql-databases)
  - [SQL vs. NoSQL Databases: What’s the Difference?](https://www.ibm.com/blog/sql-vs-nosql/)
  - [NoSQL vs. SQL Databases](https://www.mongodb.com/nosql-explained/nosql-vs-sql)
  - +1 more

## 9. Instance Types

Cloud providers offer a range of instance types to match different workload requirements. Each type provides a specific combination of CPU, memory, storage, and network capacity, organized into families optimized for general use, compute-intensive tasks, memo…

  - [AWS EC2 Instance Types](https://aws.amazon.com/ec2/instance-types)
  - [What Is Cloud Instance Type?](https://www.byteplus.com/en/what-is/cloud-instance-type)
  - [What is Cloud Instance: Types, Benefits & Best Practices](https://amnic.com/blogs/what-is-cloud-instance)

- **Virtual Machine Instances**
  - Cloud providers offer a catalog of virtual machine instance types, each with a fixed combination of CPU, memory, and network bandwidth. Instance families are optimized for differe…
  - [What is a Virtual Instances?](https://www.scaleway.com/en/virtual-instances-definition/)
  - [Compute Engine instances](https://docs.cloud.google.com/compute/docs/instances)
- **Bare Metal Cloud**
  - Bare metal cloud gives you exclusive access to a physical server with no hypervisor layer. You get the full resources of the machine without virtualization overhead, which matters…
  - [What is a bare metal server?](https://www.ibm.com/think/topics/bare-metal-dedicated-servers)
  - [What is a Bare Metal Cloud?](https://www.ovhcloud.com/en/learn/what-is-bare-metal-cloud/)
  - [Bare Metal with a Hypervisor vs. Dedicated Host: What's the difference?](https://www.youtube.com/watch?v=3xH1SAWWdl0)

## 10. Scaling

Scaling is the process of adjusting compute capacity to match demand. Cloud environments support both automatic scaling in response to real-time load and pricing-based strategies that trade reliability guarantees for lower cost. Getting scaling right reduces…

  - [Scaling Horizontally vs. Scaling Vertically](https://www.digitalocean.com/resources/article/horizontal-scaling-vs-vertical-scaling)
  - [Horizontal Vs. Vertical Scaling: Which Should You Choose?](https://www.cloudzero.com/blog/horizontal-vs-vertical-scaling/)
  - [Vertical Vs Horizontal Scaling: Key Differences You Should Know](https://www.youtube.com/watch?v=dvRFHG2-uYs)
  - [System Design Basics: Horizontal vs. Vertical Scaling](https://www.youtube.com/watch?v=xpDnVSmNFX0)

- **Auto Scaling**
  - Auto scaling automatically adjusts the number of running instances based on demand. A scaling policy monitors a metric (CPU utilization, request rate, queue depth) and triggers th…
  - [What Is Cloud Infrastructure Autoscaling?](https://www.pulumi.com/what-is/what-is-cloud-infrastructure-autoscaling/)
  - [What is auto scaling?](https://www.ibm.com/think/topics/autoscaling)
  - [Most Important Cloud Concepts - Episode 3 - Autoscaling](https://www.youtube.com/watch?v=p_ae4BFESj4)
- **Spot & Reserved Instances**
  - Spot instances (AWS) and their equivalents on other providers (preemptible VMs on GCP, spot VMs on Azure) use spare provider capacity at discounts of up to 90% compared to on-dema…
  - [What’s the Difference Between On-Demand Instances and Reserved Instances?](https://aws.amazon.com/compare/the-difference-between-on-demand-instances-and-reserved-instances/)
  - [Reserved Instances vs. Spot Instances: Maximize Your Savings Today](https://www.alphaus.cloud/en/blog/reserved-instances-vs-spot-instances-maximize-your-savings-today)
  - [Spot Instances vs. Reserved Instances: Key Differences](https://www.prosperops.com/blog/spot-instances-vs-reserved-instances/)

## 11. Core Networking

Core networking covers the fundamental building blocks of a cloud network: isolated virtual networks, subnet segmentation, routing, and address management. These are configured before any workload is deployed and form the foundation that all other networking…

  - [What is cloud networking? - Cloudflare](https://www.cloudflare.com/en-gb/learning/cloud/what-is-cloud-networking/)
  - [What is cloud networking? - Cisco](https://www.cisco.com/site/us/en/learn/topics/cloud-networking/what-is-cloud-networking.html)
  - [Cloud Networking Explained](https://www.youtube.com/playlist?list=PLOspHqNVtKAA_5N3pI49wkH4WsTkeZ_iQ)

- **VLANs & VXLAN** `(layout)`
  - VLANs (Virtual Local Area Networks) segment a physical network into isolated logical networks at Layer 2. In large-scale cloud environments, VLANs alone cannot provide enough isol…
  - [Guide to VLANs](https://www.cbtnuggets.com/blog/technology/networking/what-is-a-vlan-and-how-they-work)
  - [What is VXLAN?](https://www.hpe.com/emea_europe/en/what-is/vxlan.html)
  - [VLAN Explained](https://www.youtube.com/watch?v=jC6MJTh9fRE)
  - +1 more

## 12. Traffic Management

Traffic management controls how requests are routed, distributed, and filtered as they move through a cloud network. It covers DNS resolution, load distribution across instances, network-level security enforcement, and content delivery. These components sit b…

  - [Manage traffic and load for your workloads in Google Cloud](https://docs.cloud.google.com/architecture/infra-reliability-guide/traffic-load)
  - [Traffic management with AWS Global Accelerator](https://aws.amazon.com/blogs/networking-and-content-delivery/traffic-management-with-aws-global-accelerator/)
  - [What is Azure Traffic Manager?](https://learn.microsoft.com/en-us/azure/traffic-manager/traffic-manager-overview)

- **DNS in the Cloud**
  - Cloud DNS services resolve domain names to cloud resources and go beyond basic A record management. They support latency-based routing (directing users to the nearest region), geo…
  - [What is DNS? | How DNS works](https://www.cloudflare.com/learning/dns/what-is-dns/)
  - [How a DNS Server (Domain Name System) works.](https://www.youtube.com/watch?v=mpQZVYPuDGU)
- **Load Balancers**
  - A load balancer distributes incoming traffic across multiple backend instances to prevent any single server from becoming a bottleneck. Layer 4 load balancers operate at the TCP/U…
  - [What is cloud load balancing? | LBaaS](https://www.cloudflare.com/learning/performance/cloud-load-balancing-lbaas/)
  - [API gateway vs. Load balancer: Do you need one or both?](https://roadmap.sh/network-engineer/api-gateway-vs-load-balancer)
  - [What is Cloud Load Balancing?](https://www.youtube.com/watch?v=h8EqM6Xt3MA)
  - +1 more
- **Firewalls & Security Groups**
  - Security groups are stateful virtual firewalls attached to individual instances or network interfaces. They define which inbound and outbound traffic is allowed by port, protocol,…
  - [What are Cloud Firewalls and Network Security Groups, and How Do They Secure Workloads in the Cloud?](https://www.webasha.com/blog/what-are-cloud-firewalls-and-network-security-groups-and-how-do-they-secure-workloads-in-the-cloud)
  - [cloud Firewalls & Security Groups](https://www.anantacloud.com/post/fortify-your-cloud-the-power-of-firewalls-and-security-groups)
  - [AWS Security Groups Simply Explained: A Step-by-Step Tutorial for Beginners](https://www.youtube.com/watch?v=uYDT2SsHImQ)
- **CDN & Edge Caching**
  - A CDN (Content Delivery Network) distributes static and cacheable content (images, scripts, video, API responses) to servers located geographically close to end users, reducing la…
  - [What Is Edge Caching?](https://www.vergecloud.com/blog/what-is-edge-caching/)
  - [What is a CDN?](https://www.cloudflare.com/learning/cdn/what-is-a-cdn/)
  - [Content Delivery Network (CDN) - System Design](https://dev.to/karanpratapsingh/system-design-the-complete-course-10fo#content-delivery-network-cdn)
  - +1 more

## 13. Cloud Storage

Cloud storage provides durable, scalable, and managed storage for different types of data and access patterns. Providers offer multiple storage types suited to different use cases: object storage for unstructured data at scale, block storage for low-latency d…

  - [What is cloud storage?](https://www.ibm.com/think/topics/cloud-storage)
  - [What’s the Difference Between Block, Object, and File Storage?](https://aws.amazon.com/compare/the-difference-between-block-file-object-storage/)
  - [Types of Cloud Storage Explained in 5 minutes - Block, File, Object](https://www.youtube.com/watch?v=4Rr8FljgHxA)

- **Object Storage**
  - Object storage stores data as discrete objects, each consisting of the data itself, metadata, and a unique identifier, in a flat namespace without folder hierarchy. Access is thro…
  - [What is Object Storage?](https://www.cloudflare.com/learning/cloud/what-is-object-storage/)
  - [What is Object Storage?](https://www.youtube.com/watch?v=ZfTOQJlLsAs)
- **Block Storage**
  - Block storage provides raw storage volumes that attach to instances and behave like physical disks. The operating system formats them with a filesystem and reads and writes to the…
  - [What is Block Storage?](https://aws.amazon.com/what-is/block-storage/)
  - [Block vs. File Storage](https://www.youtube.com/watch?v=PmxWTTpXNLI)
- **File Storage**
  - File storage provides a managed shared filesystem accessible by multiple instances simultaneously over standard protocols like NFS or SMB. Unlike block storage, which is attached…
  - [What is file storage?](https://www.ibm.com/think/topics/file-storage)
  - [File Storage VS Object Storage | System Design](https://www.youtube.com/watch?v=AV4Ei1qW89o)
- **NAS and SAN**
  - NAS (Network Attached Storage) provides file-level storage access over a network, typically using NFS or SMB protocols. SAN (Storage Area Network) provides block-level storage acc…
  - [NAS vs SAN - What are the differences?](https://www.backblaze.com/blog/whats-the-diff-nas-vs-san/)
  - [What is a NAS](https://www.youtube.com/watch?v=ZwhT-KI16jo)
  - [What is a Storage Area Network](https://www.youtube.com/watch?v=7eGw4vhyeTA)

## 14. Data Lifecycle

Data lifecycle management controls how stored data moves, ages, and is eventually retired or preserved. Cloud providers offer tiered storage classes that automatically shift data to cheaper storage as it ages, along with tools to enforce retention periods, pr…

  - [Cloud data lifecycle: a deep dive](https://www.devoteam.com/expert-view/cloud-data-lifecycle-a-deep-dive-part-1/)
  - [What is data lifecycle management (DLM)?](https://www.ibm.com/think/topics/data-lifecycle-management)

- **Storage Classes & Tiering**
  - Cloud object storage services offer multiple storage classes with different cost and retrieval trade-offs. Hot tiers store frequently accessed data at higher cost per GB but with…
  - [What is Cloud Tiering and How Does it Work?](https://wasabi.com/learn/what-is-cloud-tiering)
  - [Choosing the Right Cloud Storage Tier](https://www.commvault.com/explore/choosing-the-right-cloud-storage-tier)
  - [What Is Tiered Storage?](https://www.youtube.com/watch?v=C60ckS2110Y&t=132s)
- **Data Archiving**
  - Data archiving is the long-term retention of data that is rarely accessed but must be preserved for compliance, legal, or historical purposes. Archive storage classes are designed…
  - [What is Data Archiving?](https://aws.amazon.com/what-is/data-archiving/)
  - [What Is Data Archiving? Benefits and Considerations](https://cloudian.com/guides/data-backup/data-archive/)
  - [Understanding the Difference Between Backing Up and Archiving](https://www.youtube.com/watch?v=yZ_vXYb2ziw)
- **Retention & Compliance**
  - Data retention policies define how long data must be stored and when it can or must be deleted. Compliance requirements (GDPR, HIPAA, SOC 2, PCI DSS) impose specific rules on data…
  - [Data Retention & Legal Compliance for Enterprise Organizations](https://www.cloudficient.com/information-governance-data-retention-legal-compliance)
  - [What is Retention Compliance?](https://www.datadynamicsinc.com/glossary-retention-compliance/)
  - [Cloud-based Data Retention - What’s the point?](https://group2000.com/articles/cloud-based-data-retention-whats-the-point/)

## 15. Serverless Computing

Serverless computing is a model where the cloud provider manages all infrastructure automatically. You deploy code (functions) that run in response to events, with no servers to provision, patch, or scale. The provider handles execution environment management…

  - [What is Serverless?](https://www.redhat.com/en/topics/cloud-native-apps/what-is-serverless)
  - [What is Serverless Computing?](https://www.cloudflare.com/en-gb/learning/serverless/what-is-serverless/)
  - [What is Serverless?](https://www.youtube.com/watch?v=vxJobGtqKVM)

- **Stateless Functions**
  - Stateless functions are small, single-purpose code segments that process data and return a result without saving any information or "state" from previous executions. Each time the…
  - [Stateful vs. stateless applications](https://www.redhat.com/en/topics/cloud-native-apps/stateful-vs-stateless)
  - [Stateful vs Stateless Architectures Explained](https://www.youtube.com/watch?v=20tpk8A_xa0&t=54s)
- **Event-Driven Architecture**
  - Event-driven architecture is a design pattern where services communicate by producing and consuming events rather than making direct calls to each other. An event (a file upload,…
  - [Event Driven Architecture Style](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/event-driven)
  - [Event-driven Architecture](https://aws.amazon.com/event-driven-architecture/)
  - [Event-Driven Architecture: Explained in 7 Minutes!](https://www.youtube.com/watch?v=gOuAqRaDdHA)
- **Serverless Platforms**
  - The main serverless platforms are AWS Lambda, Google Cloud Run Functions, and Azure Functions. Each executes code in short-lived, stateless containers triggered by events from the…
  - [AWS Lambda](https://aws.amazon.com/pm/lambda/?trk=41fce8f9-859d-458d-91a7-445bb509a333&sc_channel=ps&ef_id=CjwKCAjwi-zWBhAdEiwAqlRf-DQb2l9z24ukCSlsrqblTM3P12rEF5piD8BmFR2svRmChmStYpafAxoCj7UQAvD_BwE:G:s&gads_camp=23528572748&gads_ag=191938386182&gads_ad=802094701905&gads_kw=amazon%20lambda&gads_matchtype=p&gads_network=g&gads_device=c&gads_geo=9221709&gad_campaignid=23528572748&gbraid=0AAAAADjHtp9akPtMJSP2pwVmkTuiE59Hc&gclid=CjwKCAjwi-zWBhAdEiwAqlRf-DQb2l9z24ukCSlsrqblTM3P12rEF5piD8BmFR2svRmChmStYpafAxoCj7UQAvD_BwE)
  - [Google Cloud Run Functions](https://cloud.google.com/functions?hl=en)
  - [Azure Functions](https://azure.microsoft.com/en-us/products/functions)
  - +2 more
- **Trade-offs of Serverless**
  - Serverless reduces operational overhead but introduces its own constraints. Cold starts add latency on the first invocation after a period of inactivity, which matters for latency…
  - [Serverless doesn’t mean free: Tradeoffs every engineering team should know](https://proxify.io/articles/serverless-doesnt-mean-free-engineering-tradeoffs)
  - [Why serverless? Advantages and disadvantages of serverless computing explained](https://dev.to/florianlenz/why-serverless-advantages-and-disadvantages-of-serverless-computing-explained-2m1m)

## 16. Microservices

Microservices is an architectural style that structures an application as a collection of small, independently deployable services, each responsible for a specific business capability and owning its own data store. Services communicate over APIs or message qu…

  - [Pattern: Microservice Architecture](https://microservices.io/patterns/microservices.html)
  - [Microservices 101](https://thenewstack.io/microservices-101/)
  - [Introduction to Microservices](https://aws.amazon.com/microservices/)
  - [What Are Microservices Really All About? (And When Not To Use It)](https://www.youtube.com/watch?v=lTAcCNbJ7KE&t=22s)

- **Monolithic vs Microservices**
  - A monolithic application packages all functionality into a single deployable unit. Every feature shares the same codebase, runtime, and database, making it straightforward to deve…
  - [Pattern: Monolithic Architecture](https://microservices.io/patterns/monolithic.html)
  - [Monolithic Architecture - Advantages & Disadvantages](https://datamify.medium.com/monolithic-architecture-advantages-and-disadvantages-e71a603eec89)
  - [Overview of Monolithic Architecture](https://www.atlassian.com/microservices/microservices-architecture/microservices-vs-monolith)
  - +1 more
- **Microservices Communication**
  - Services in a microservices architecture communicate either synchronously or asynchronously. Synchronous communication uses HTTP/REST or gRPC: the caller waits for a response befo…
  - [Communication between microservices](https://www.izertis.com/en/w/blog/communication-between-microservices-strategies)
  - [Communication in a microservice architecture](https://learn.microsoft.com/en-us/dotnet/architecture/microservices/architect-microservice-container-applications/communication-in-microservice-architecture)
  - [All Microservices Communication Styles in 6 minutes](https://www.youtube.com/watch?v=IFkDbsgn8yg)
- **Service Mesh**
  - A service mesh is an infrastructure layer that handles service-to-service communication in a microservices architecture. It manages traffic routing, load balancing, retries, timeo…
  - [What is a Service Mesh (AWS blog)?](https://aws.amazon.com/what-is/service-mesh/)
  - [What is a Service Mesh (RedHat blog)?](https://www.redhat.com/en/topics/microservices/what-is-a-service-mesh)
  - [What is a Service Mesh?](https://www.youtube.com/watch?v=vh1YtWjfcyk)

## 17. Edge Computing

Edge computing moves compute closer to where data is generated or consumed, rather than sending everything to a centralized cloud region. This reduces latency for time-sensitive workloads and lowers bandwidth costs by processing data locally before sending su…

  - [What is Edge Computing - Cloudflare Docs](https://www.cloudflare.com/learning/serverless/glossary/what-is-edge-computing/)
  - [What is Edge Computing? Is It More Than a Buzzword?](https://www.howtogeek.com/devops/what-is-edge-computing-is-it-more-than-a-buzzword/)
  - [What is edge computing?](https://www.youtube.com/watch?v=cEOUeItHDdo)

- **Edge vs Cloud**
  - Cloud computing centralizes compute in large, efficient data centers with global reach but introduces latency for users and devices far from those regions. Edge computing distribu…
  - [What’s the Difference Between Edge Computing and Cloud Computing?](https://blogs.nvidia.com/blog/difference-between-cloud-and-edge-computing/)
  - [Cloud vs. edge](https://www.redhat.com/en/topics/cloud-computing/cloud-vs-edge)
  - [Edge Computing Vs. Cloud Computing - Key Differences to Know | Intellipaat](https://www.youtube.com/watch?v=Jn9yBBymXbQ)

## 18. AI/ML Services

Cloud providers offer managed AI and machine learning services that remove the need to build and maintain ML infrastructure from scratch. These range from pre-trained model APIs (vision, speech, translation, natural language) to fully managed training and ser…

  - [What is AI in cloud computing?](https://www.cisco.com/site/us/en/learn/topics/artificial-intelligence/what-is-ai-in-cloud-computing.html)
  - [AI and Machine Learning with Google Cloud](https://www.youtube.com/playlist?list=PLIivdWyY5sqJdmVMjLI8iCul14XkTRosn)
  - [AWS' AI/ML services Explained in 5 minutes](https://www.youtube.com/watch?v=ILyXfchUreY&t=103s)
  - [Managing AI Models in Azure Machine Learning](https://www.youtube.com/watch?v=M4bnJi3GpCU)

*No subtopics.*

## 19. CI/CD

CI/CD (Continuous Integration and Continuous Delivery) is the practice of automating the build, test, and deployment of software so that changes can be released reliably and frequently. In cloud environments, CI/CD pipelines integrate with container registrie…

  - [What is CI/CD? Continuous Integration and Continuous Delivery](https://www.guru99.com/continuous-integration.html)
  - [Continuous Integration vs Delivery vs Deployment](https://www.guru99.com/continuous-integration-vs-delivery-vs-deployment.html)
  - [CI/CD Explained in 5 Minutes](https://www.youtube.com/watch?v=ddDJxFnv-qs)

- **CI/CD Pipelines**
  - A CI/CD pipeline is an automated workflow that runs whenever code changes are committed. Continuous Integration (CI) builds and tests the change to verify it does not break existi…
  - [CI/CD Pipelines - GitLab](https://docs.gitlab.com/ee/ci/pipelines/)
  - [Automate your workflow - Github Actions](https://github.com/features/actions)
  - [What is a CI/CD pipeline?](https://www.redhat.com/en/topics/devops/what-cicd-pipeline)
  - +1 more
- **Artifact Registries**
  - An artifact registry stores versioned build outputs produced by CI pipelines: container images, compiled binaries, and software packages. Registries sit between the build system a…
  - [Artifact Registry overview - GCP](https://docs.cloud.google.com/artifact-registry/docs/overview)
  - [What Is Artifact Registry? | DevOps Academy](https://www.harness.io/harness-devops-academy/what-is-artifact-registry)
- **Deployment Strategies**
  - Deployment strategies control how new application versions are released to minimize risk and downtime. A blue/green deployment maintains two identical environments and switches al…
  - [Deployment strategies: Types, trade-offs, and how to choose](https://circleci.com/blog/deployment-strategies-types-trade-offs-and-how-to-choose/#c-consent-modal)
  - [CI/CD deployment: top 6 strategies and how to make them work](https://octopus.com/devops/ci-cd/ci-cd-deployment/)
  - [Top 5 Most-Used Deployment Strategies](https://www.youtube.com/watch?v=AWVTKBUnoIg)

## 20. Container Orchestration

Container orchestration automates the deployment, scaling, networking, and lifecycle management of containers across a cluster of machines. Running containers in production at scale requires scheduling containers onto nodes with available resources, restartin…

  - [What is Container Orchestration?](https://www.redhat.com/en/topics/containers/what-is-container-orchestration)
  - [What is Kubernetes?](https://kubernetes.io/docs/tutorials/kubernetes-basics/)
  - [Container Orchestration Explained](https://www.youtube.com/watch?v=kBF6Bvth0zw)

- **Kubernetes**
  - Kubernetes is the standard container orchestration platform. You define workloads as declarative specs (Pods, Deployments, StatefulSets, Services) and Kubernetes continuously reco…
  - [Visit the Dedicated Kubernetes Roadmap](https://roadmap.sh/kubernetes)
  - [Kubernetes Docs](https://kubernetes.io/docs/home/)
  - [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes)
  - +2 more
- **GitOps**
  - GitOps is an operational model where Git is the single source of truth for both application and infrastructure configuration. All changes are made through pull requests and code r…
  - [What is GitOps](https://octopus.com/devops/gitops/?utm_source=roadmap&utm_medium=link&utm_campaign=devops-gitops)
  - [GitOps Interactive Benefits Diagram](https://octopus.com/devops/gitops/interactive-diagrams/?utm_source=roadmap&utm_medium=link&utm_campaign=devops-gitops)
  - [GitOps Maturity Model](https://octopus.com/devops/gitops/gitops-maturity-model/?utm_source=roadmap&utm_medium=link&utm_campaign=devops-gitops)
  - +1 more

## 21. Infrastructure as Code

Infrastructure as Code treats cloud resources the same way software treats application logic: defined in files, stored in version control, reviewed through pull requests, and applied through automated tooling. It replaces manual console clicks with reproducib…

  - [What Is Infrastructure as Code?](https://www.cisco.com/site/us/en/learn/topics/computing/what-is-iac.html)
  - [Infrastructure-as-Code (IaC): Benefits And Best Practices](https://www.fortinet.com/resources/cyberglossary/infrastructure-as-code)
  - [What is Infrastructure as Code?](https://www.youtube.com/watch?v=zWw2wuiKd5o)

- **Terraform**
  - Terraform is a provider-agnostic IaC tool that uses a declarative configuration language (HCL) to define infrastructure across AWS, GCP, Azure, and hundreds of other providers. Yo…
  - [Visit the Dedicated Terraform Roadmap](https://roadmap.sh/terraform)
  - [Terraform Docs](https://developer.hashicorp.com/terraform/docs)
  - [Terraform Backend: How it Works and How to Configure it](https://roadmap.sh/terraform/backend)
  - +1 more
- **Configuration Management**
  - Configuration management tools manage the state of software and settings on existing servers. Ansible, Chef, and Puppet are the main tools. Where IaC provisions infrastructure, co…
  - [What is Configuration Management?](https://www.atlassian.com/microservices/microservices-architecture/configuration-management)
  - [What is configuration management? - RedHat](https://www.redhat.com/en/topics/automation/what-is-configuration-management)
  - [Why You Need to Learn Configuration Management](https://www.youtube.com/watch?v=9In7ysQJGBs)
- **Levels of Automation**
  - Cloud automation exists on a spectrum. At the lowest level, engineers run manual commands through a console or CLI. Scripts automate repetitive tasks but require manual execution.…
  - [What is cloud automation?](https://www.ibm.com/think/topics/cloud-automation)
  - [The Autonomous Cloud Optimization Spectrum: 6 Levels of Autonomy](https://sedai.io/blog/autonomous-cloud-spectrum)
  - [What is Cloud Automation? (and why you need to learn it)](https://www.youtube.com/watch?v=gO5ItcaIUrY&)

## 22. Access Control

Access control defines who can perform which actions on which cloud resources. It is implemented through identity systems, permission policies, and role assignments. Getting access control right means following the principle of least privilege: every user, se…

  - [Best Cloud-Based Access Control Systems](https://www.acresecurity.com/blog/best-cloud-based-access-control-systems)
  - [Overview of access control - GCP](https://docs.cloud.google.com/storage/docs/access-control)
  - [What is Access Control?](https://www.youtube.com/watch?v=GgquXOl4_t0)

- **Shared Responsibility Model**
  - The shared responsibility model defines which security tasks the cloud provider handles and which the customer must handle. The provider is responsible for the security of the clo…
  - [Shared Responsibility Model](https://aws.amazon.com/compliance/shared-responsibility-model/)
  - [What is the shared responsibility model for cloud security?](https://www.sysdig.com/learn-cloud-native/shared-responsibility-model-for-cloud-security)
  - [The Shared Responsibility Model For Cloud Simplified](https://www.youtube.com/watch?v=fWYC2HQKdm8)
- **IAM** `(layout)`
  - IAM (Identity and Access Management) is the system that controls who can access cloud resources and what they can do with them. Every action in a cloud environment (launching an i…
  - [IAM - User Guide](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html)
  - [Introduction to Identity and Access Management (IAM)](https://auth0.com/docs/get-started/identity-fundamentals/identity-and-access-management)
  - [What is identity and access management (IAM)?](https://www.ibm.com/think/topics/identity-access-management)
  - +1 more
- **RBAC**
  - RBAC (Role-Based Access Control) assigns permissions to roles rather than to individual users. Users or service accounts are then assigned roles, inheriting the permissions those…
  - [Role-Based Access Control](https://auth0.com/docs/manage-users/access-control/rbac)
  - [What is Role-based Access Control (RBAC)?](https://www.redhat.com/en/topics/security/what-is-role-based-access-control)
  - [Role-based Access Control (RBAC) vs. Attribute-based Access Control (ABAC)](https://www.youtube.com/watch?v=rvZ35YW4t5k)

## 23. Data Protection

Data protection covers the controls that keep sensitive data secure at rest, in transit, and throughout its lifecycle. In cloud environments, this includes encryption, secrets management, and compliance with privacy regulations. These controls apply across st…

  - [Backup & Restore - AWS](https://aws.amazon.com/solutions/resilience/backup-restore/)
  - [Why backup should be a part of your cyber resilience plan?](https://www.youtube.com/watch?v=S8BIkoHlU_0)
  - [Data Security: Protect your critical data (or else)](https://www.youtube.com/watch?v=N8xEgSe5RwE&t=35s)

- **Zero Trust**
  - Zero Trust is a security model based on the principle of never trust, always verify. No user or system is trusted by default, even if they are inside the corporate network. Every…
  - [What is zero trust?](https://www.ibm.com/think/topics/zero-trust)
  - [Zero Trust security | What is a Zero Trust network?](https://www.cloudflare.com/learning/security/glossary/what-is-zero-trust/)
  - [Cybersecurity and Zero Trust](https://www.youtube.com/watch?v=FMMWSLIcaME)
- **Encryption**
  - Encryption protects data by transforming it into an unreadable format that can only be decoded with the correct key. Encryption at rest protects stored data (in databases, object…
  - [Encryption Course](https://www.internetsociety.org/learning/encryption/)
  - [What is encryption?](https://www.cloudflare.com/learning/ssl/what-is-encryption/)
  - [What Is Cloud Encryption?](https://www.zscaler.com/es/resources/security-terms-glossary/what-is-cloud-encryption)
  - +1 more
- **Secrets Management**
  - Secrets management is the practice of storing, accessing, and rotating sensitive values (API keys, database passwords, certificates, tokens) securely. Hardcoding secrets in applic…
  - [How to Manage Secrets in Web Applications?](https://cs.fyi/guide/secret-management-best-practices)
  - [What Is Secrets Management?](https://www.sysdig.com/learn-cloud-native/what-is-secrets-management)
  - [AWS Secrets Management Website](https://aws.amazon.com/secrets-manager/)
  - +1 more
- **Privacy & Compliance**
  - Cloud compliance means meeting regulatory and legal requirements for how data is stored, processed, and accessed. Common frameworks include GDPR (EU data privacy), HIPAA (US healt…
  - [Understanding Data Privacy Compliance](https://www.salesforce.com/platform/data-privacy-compliance/what-is-data-privacy-compliance/)
  - [What is Cyber Security Compliance?](https://www.comptia.org/content/articles/what-is-cybersecurity-compliance)

## 24. Pricing Models

Cloud providers offer several pricing models that trade cost for flexibility and commitment. On-demand pricing charges by the second or hour with no commitment. Reserved and committed-use pricing offers significant discounts in exchange for a term commitment.…

  - [Cloud Pricing Models: How to Choose the Right One in 2026](https://www.finout.io/blog/cloud-pricing-models)
  - [How does cloud pricing work?](https://www.akamai.com/glossary/how-does-cloud-pricing-work)

- **Cost Monitoring and Budgets**
  - Cloud costs are dynamic and can grow unexpectedly as workloads scale or resources are left running. Cost monitoring tools (AWS Cost Explorer, GCP Cost Management, Azure Cost Analy…
  - [Managing your costs with AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)
  - [Tutorial: Create and manage budgets in Azure](https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets?tabs=psbudget)
  - [Cost Management in GCP](https://cloud.google.com/cost-management?hl=en)
- **Resource Optimization**
  - Resource optimization reduces cloud spend by eliminating waste and right-sizing infrastructure. Common patterns include terminating unused instances and idle resources, downsizing…
  - [What is cloud optimization?](https://www.ibm.com/think/topics/cloud-optimization)
  - [Cloud Resource Optimization: Best Practices & Example](https://kubex.ai/cloud-resource-optimization/)
- **FinOps**
  - FinOps (Cloud Financial Operations) is a practice and organizational model for managing cloud spending collaboratively across engineering, finance, and business teams. It brings f…
  - [What is FinOps?](https://www.ibm.com/think/topics/finops)
  - [What is Cloud FinOps?](https://cloud.google.com/learn/what-is-finops?hl=en)
  - [What is FinOps ? | FinOps explained in 10 mins](https://www.youtube.com/watch?v=UcnHCjp20YQ)
  - +1 more

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Basic Terminology

- **Distributed Systems**
  - A distributed system is a group of independent machines that communicate over a network and work together as one system. Most cloud services are built this way, from load-balanced…
- **Cloud vs On-Premises**
  - On-premises infrastructure means owning and operating physical servers in your own data center or server room. Cloud infrastructure means renting virtualized resources from a prov…
- **Region, Availability Zone**
  - A region is a geographic area where a cloud provider operates one or more data centers, such as us-east-1 or europe-west1. Within a region, availability zones are physically separ…
- **Instance**
  - An instance is a single virtual server running in the cloud. You choose its size (CPU, memory, storage) from a catalog of instance types and pay for it by the second or hour. Inst…
- **Cluster**
  - A cluster is a group of servers (or instances) that work together as a single system. Clusters are used to distribute workloads, provide redundancy, and scale horizontally. Kubern…
- **Multi-Tenancy**
  - Multi-tenancy means multiple customers share the same physical infrastructure, with each customer's data and workloads isolated from the others. Cloud providers are multi-tenant b…
- **Elasticity**
  - Elasticity is the ability of a system to automatically provision and release resources in response to demand. A highly elastic system scales out when traffic increases and scales…
- **Scalability**
  - Scalability is the capacity of a system to handle growing demand. Vertical scaling adds more power to a single machine (bigger instance). Horizontal scaling adds more machines. Cl…

### Pre-requisites

- **Python**
  - Python is a general-purpose programming language widely used for scripting, automation, and interacting with cloud APIs. In a cloud context, it is the go-to language for writing i…
- **Linux**
  - Linux is the operating system that runs the vast majority of cloud servers, containers, and managed services. Working in the cloud means reading logs, navigating filesystems, mana…
- **Shell / Bash**
  - Bash is the default shell on most Linux systems and the primary language for writing automation scripts in cloud environments. It is used to chain commands, manage files, interact…
- **Version Control**
  - Version control tracks changes to code and configuration over time, enabling collaboration and rollback. Git is the standard tool. In cloud workflows, version control is the found…
- **Networking Basics**
  - Networking basics covers the fundamental concepts that underpin how computers communicate: IP addresses, subnets, ports, protocols (TCP, UDP, HTTP, HTTPS), and DNS. Cloud networki…
- **Cybersecurity Basics**
  - Cybersecurity basics covers the core concepts a cloud practitioner needs before working with security services: what encryption is and how it works, what a firewall does, what a c…

### Cloud Models

- **Provisioning**
  - Provisioning is the process of setting up and configuring cloud resources so they are ready to use. This includes creating instances, allocating storage, configuring networks, and…
- **Latency & Throughput**
  - Latency is the time it takes for a single request to travel from sender to receiver and back. Throughput is the amount of data or number of requests a system can handle per unit o…

### Cloud Infrastructure

- **AWS**
  - AWS (Amazon Web Services) is the largest cloud provider by market share, launched by Amazon in 2006. It offers over 200 services across compute, storage, networking, databases, ma…

### Other side boxes

- **GCP**
  - GCP (Google Cloud Platform) is Google's public cloud, known for its strengths in data analytics, machine learning, and Kubernetes, which Google originally developed. BigQuery, Ver…
- **Azure**
  - Microsoft Azure is the second-largest cloud provider, with particular strength in enterprise environments due to its deep integration with Microsoft products such as Active Direct…
- **Virtual Private Cloud (VPC)**
  - A VPC (Virtual Private Cloud) is a logically isolated network you define within a cloud provider's infrastructure. Your cloud resources run inside it, invisible to other customers…
- **Subnets & Routing**
  - A VPC is divided into subnets, each assigned a CIDR block and typically tied to a specific availability zone. Public subnets have a route to an internet gateway, making resources…
- **NAT & IP Management**
  - Resources in private subnets often need to make outbound requests to the internet (to download updates, call external APIs) without being reachable from outside. A NAT gateway han…
- **VPN & Direct Connect**
  - VPN (Virtual Private Network) tunnels encrypted traffic between an on-premises network and a cloud VPC over the public internet. It is quick to set up and low cost but shares band…

### Cloud Networking

- **SDN**
  - SDN (Software-Defined Networking) separates the network control plane, which decides where traffic goes, from the data plane, which actually forwards packets. In cloud environment…

## Needs a human look

- 1 archived items could not be placed

## Unplaced archived items

- Control Loops & Controllers (`LBm5WZWdvXc_kNaeEDlX0`): no matching graph node
