# Docker Roadmap

**Track:** `docker`
**Type:** skill
**Source stats:** 57 content boxes, 29 content edges, 10 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. What is Docker?

Docker is an open-source platform that automates application deployment, scaling, and management using lightweight, portable containers. Containers are standalone executable units containing all necessary dependencies, libraries, and configuration files for c…

  - [Docker](https://www.docker.com/)
  - [Docker Docs](https://docs.docker.com/)
  - [Introduction to Docker: Containers, Images & Your First Container (Hands-on)](https://prepare.sh/tutorial/introduction-to-docker-containers-images-your-first-container)

- **What are Containers?**
  - Containers are lightweight, portable, and isolated software environments that package applications with their dependencies for consistent execution across different platforms. The…
  - [Introduction to Containers - AWS Skill Builder](https://explore.skillbuilder.aws/learn/course/106/introduction-to-containers)
  - [What is a Container?](https://www.docker.com/resources/what-container/)
- **Need for Containers**
  - Containers solve environment inconsistency issues when working in teams by standardizing runtime environments. Before containers, significant time was lost configuring local envir…
  - [Need for Containers](https://www.redhat.com/en/topics/containers)
- **Bare Metal vs VM vs Containers**
  - Bare metal runs applications directly on hardware with maximum performance but limited flexibility. VMs use hypervisors to run multiple OS instances with strong isolation but high…
  - [History of Virtualization](https://courses.devopsdirective.com/docker-beginner-to-pro/lessons/01-history-and-motivation/03-history-of-virtualization)
  - [Bare Metal Machine](https://glossary.cncf.io/bare-metal-machine/)
  - [What is a Virtual Machine?](https://azure.microsoft.com/en-au/resources/cloud-computing-dictionary/what-is-a-virtual-machine)
- **Docker and OCI**
  - The Open Container Initiative (OCI) is a Linux Foundation project which aims at creating industry standards for container formats and runtimes. Its primary goal is to ensure the c…
  - [Open Container Initiative](https://opencontainers.org/)
  - [OCI - Wikipedia](https://en.wikipedia.org/wiki/Open_Container_Initiative)

## 2. Underlying Technologies

Docker containers use Linux kernel technologies for isolation and resource management: namespaces for process isolation, cgroups for resource limits, and union filesystems for efficient layered storage. These enable lightweight, portable, and secure container…

  - [Underlying Technologies](https://www.docker.com/resources/what-container/#underlying-technologies)
  - [Underlying Technologies - Medium](https://medium.com/@furkan.turkal/how-does-docker-actually-work-the-hard-way-a-technical-deep-diving-c5b8ea2f0422)
  - [Containers - Namespaces, Cgroups and Overlay Filesystem](https://www.youtube.com/watch?v=wJdDWc6zO4U)

- **What are Namespaces?**
  - Docker namespaces are a Linux kernel feature that creates isolated environments for containers by providing separate instances of global system resources. Docker uses PID, NET, MN…
  - [Docker Namespaces](https://docs.docker.com/engine/security/userns-remap/)
  - [Linux Namespaces](https://man7.org/linux/man-pages/man7/namespaces.7.html)
- **cgroups** `(layout)`
  - cgroups (control groups) are Linux kernel features that limit and manage system resources like CPU, memory, and I/O for process groups. Docker uses cgroups to enforce resource con…
  - [Control Groups](https://www.docker.com/resources/what-container/#control-groups)
  - [Control Groups - Medium](https://medium.com/@furkan.turkal/how-does-docker-actually-work-the-hard-way-a-technical-deep-diving-c5b8ea2f0422)
  - [An introduction to cgroups, runc & containerD](https://www.youtube.com/watch?v=u1LeMndEk70)
- **Union Filesystems**
  - Union filesystems (UnionFS) create virtual, layered file structures by overlaying multiple directories without modifying originals. Docker uses this to manage storage efficiently…
  - [AUFS (Advanced Multi-Layered Unification Filesystem)](http://aufs.sourceforge.net/)
  - [OverlayFS (Overlay Filesystem)](https://www.kernel.org/doc/html/latest/filesystems/overlayfs.html)
  - [Btrfs (B-Tree Filesystem)](https://btrfs.readthedocs.io/en/stable/)
  - +1 more

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Linux Fundamentals

- **Package Managers**
  - Package managers are tools used to install, update, and manage software packages on Linux systems. Since most Docker images are based on Linux distributions, understanding package…
- **Users / Groups Permissions**
  - Linux users, groups, and file permissions control access to files and resources on the system. In Docker, understanding these concepts is important because containers run processe…
- **Shell Commands**
  - Shell commands are the fundamental way to interact with Linux-based systems that Docker containers typically run on. Understanding commands like `ls`, `cd`, `cp`, `mv`, `rm`, `chm…
- **Shell Scripting**
  - Shell scripting involves writing scripts using shell languages like Bash to automate tasks and workflows. In the context of Docker, shell scripts are commonly used in Dockerfiles…

### Web Development

- **Programming Languages**
  - Having proficiency in at least one programming language is essential before working with Docker, as containers are ultimately used to package and run applications. Whether you wor…
- **Application Architecture**
  - Application architecture in containerized environments focuses on designing applications to leverage containerization benefits. This includes microservices patterns, service decom…

## 3. Installation Setup

Docker provides Docker Desktop, a desktop application that simplifies installation and setup with GUI capabilities. Alternatively, you can install Docker Engine for command-line only functionality without graphical interface components.

  - [Docker Desktop website](https://www.docker.com/products/docker-desktop)
  - [Docker Engine](https://docs.docker.com/engine/install/)

- **Docker Desktop**
  - Docker Desktop is a comprehensive development environment for Windows, macOS, and Linux with a GUI. It includes Docker Engine, CLI, Buildx, Extensions, Compose, Kubernetes, and cr…
  - [Docker Desktop Documentation](https://docs.docker.com/desktop/)
  - [Docker Get Started Guide](https://docs.docker.com/get-started/)
  - [Docker Hub](https://hub.docker.com/)
- **Docker Engine**
  - Docker Engine is the core open-source containerization runtime that creates and manages containers, builds images, and provides the Docker API. It runs on Linux, Windows, and macO…
  - [Docker Engine Installation Guide](https://docs.docker.com/engine/install/)
  - [Docker Engine - Docker Documentation](https://docs.docker.com/engine/)
  - [Docker Engine for Linux Servers Setup and Tips](https://www.youtube.com/watch?v=YeF7ObTnDwc)

## 4. Docker Basics

Docker is a platform that simplifies building, packaging, and deploying applications in lightweight, portable containers. Key components include Dockerfiles (build instructions), Images (snapshots), and Containers (running instances). Essential commands cover…

*No subtopics.*

## 5. Data Persistence in Docker

Docker enables you to run containers that are isolated pieces of code, including applications and their dependencies, separated from the host operating system. Containers are ephemeral by default, which means any data stored in the container will be lost once…

  - [Data Persistence - Docker Documentation](https://docs.docker.com/get-started/docker-concepts/running-containers/persisting-container-data/)
  - [Docker Volumes vs Bind Mounts: How to Persist Container Data (Hands-on)](https://prepare.sh/tutorial/docker-volumes-vs-bind-mounts-how-to-persist-container-data)

- **Ephemeral FS**
  - By default, the storage within a Docker container is ephemeral, meaning that any data changes or modifications made inside a container will only persist until the container is sto…
  - [Data Persistence - Docker Documentation](https://docs.docker.com/get-started/docker-concepts/running-containers/persisting-container-data/)
  - [Docker Concepts - Persisting container data](https://www.youtube.com/watch?v=10_2BjqB_Ls)
- **Volume Mounts**
  - Volume mounts are a way to map a folder or file on the host system to a folder or file inside a container. This allows the data to persist outside the container even when the cont…
  - [Docker Volumes](https://docs.docker.com/storage/volumes/)
  - [Docker Volume Flags](https://docs.docker.com/storage/bind-mounts/#choose-the--v-or---mount-flag)
  - [Docker Volumes explained in 6 minutes](https://www.youtube.com/watch?v=p2PH_YPCsis)
- **Bind Mounts**
  - Bind mounts have limited functionality compared to volumes. When you use a bind mount, a file or directory on the host machine is mounted into a container. The file or directory i…
  - [Docker Bind Mounts](https://docs.docker.com/storage/bind-mounts/)

## 6. Using Third Party Images

Third-party images are pre-built Docker container images that are available on Docker Hub or other container registries. These images are created and maintained by individuals or organizations and can be used as a starting point for your containerized applica…

  - [Docker Hub Registry](https://hub.docker.com/)
  - [Malicious Base Images: Hands-on Exercise](https://ransomleak.com/exercises/malicious-base-images/)

- **Using Databases** `(layout)`
  - Running your database in a Docker container can help streamline your development process and ease deployment. Docker Hub provides numerous pre-made images for popular databases su…
  - [Containerized Databases](https://docs.docker.com/guides/use-case/databases/)
  - [How to Setup MySQL Database with Docker](https://www.youtube.com/watch?v=igc2zsOKPJs)
- **Command Line Utilities** `(layout)`
  - Docker images can include command line utilities or standalone applications that we can run inside containers.
  - [Docker Images](https://docs.docker.com/engine/reference/commandline/images/)
  - [Docker Run](https://docs.docker.com/reference/cli/docker/container/run/)
  - [Docker Pull](https://docs.docker.com/engine/reference/commandline/pull/)

## 7. Building Container Images

Container images are executable packages that include everything required to run an application: code, runtime, system tools, libraries, and settings. By building custom images, you can deploy applications seamlessly with all their dependencies on any Docker-…

  - [Docker Build Overview](https://docs.docker.com/build/concepts/overview)
  - [Docker Image Builder](https://docs.docker.com/reference/cli/docker/buildx/build/)
  - [Dockerfile Reference](https://docs.docker.com/engine/reference/builder/)
  - [Dockerfile Examples](https://github.com/dockersamples)

- **Dockerfile** `(layout)`
  - A Dockerfile is a text document that contains a list of instructions used by the Docker engine to build an image. Each instruction in the Dockerfile adds a new layer to the image.…
  - [Dockerfile Reference](https://docs.docker.com/engine/reference/builder/)
  - [Dockerfile Best Practices](https://docs.docker.com/develop/develop-images/dockerfile_best-practices/)
  - [Dockerfile Examples](https://github.com/dockersamples)
  - +1 more
- **Efficient Layer Caching** `(layout)`
  - When building container images, Docker caches the newly created layers. These layers can then be used later on when building other images, reducing the build time and minimizing b…
  - [Docker Layer Caching](https://docs.docker.com/build/cache/)
  - [Docker Fundamentals: Layers, Directives & Port Mapping (Hands-on)](https://prepare.sh/tutorial/docker-fundamentals-layers-directives-port-mapping)
  - [Layer Caching](https://www.youtube.com/watch?v=_nMpndIyaBU)
- **Reducing Image Size** `(layout)`
  - Reducing Docker image size is crucial for optimizing storage, transfer speeds, and deployment times. Key strategies include using minimal base images like Alpine Linux, leveraging…
  - [Multi-stage builds](https://docs.docker.com/build/building/multi-stage/)
  - [Docker Best Practices](https://docs.docker.com/develop/develop-images/dockerfile_best-practices/)
  - [Docker Multi-Stage Builds & Image Optimization (Hands-on)](https://prepare.sh/tutorial/docker-multi-stage-builds-image-optimization)

## 8. Container Registries

A Container Registry is a centralized storage and distribution system for Docker container images. It allows developers to easily share and deploy applications in the form of these images. Container registries play a crucial role in the deployment of containe…

  - [Docker Registry](https://docs.docker.com/registry/)
  - [Docker Hub](https://hub.docker.com/)
  - [Artifact Registry](https://cloud.google.com/artifact-registry)
  - [Amazon ECR](https://aws.amazon.com/ecr/)
  - +2 more

- **DockerHub**
  - Docker Hub is a cloud-based registry service that serves as the primary public repository for Docker container images. It allows users to store, share, and distribute Docker image…
  - [DockerHub](https://hub.docker.com/)
  - [DockerHub Repositories](https://docs.docker.com/docker-hub/repos/)
  - [DockerHub Webhooks](https://docs.docker.com/docker-hub/webhooks/)
- **DockerHub Alternatives** `(layout)`
  - Container images can be stored in many different registries, not just Dockerhub. Most major cloud platforms now provide container registries such as "Artifact Registry" on Google…
  - [DockerHub](https://hub.docker.com/)
  - [Artifact Registry](https://cloud.google.com/artifact-registry)
  - [Amazon ECR](https://aws.amazon.com/ecr/)
  - +2 more
- **Image Tagging Best Practices** `(layout)`
  - Docker image tagging best practices center on creating clear, consistent, and informative labels. Adopt semantic versioning for releases, avoid the ambiguous "latest" tag in produ…
  - [Docker Tags](https://docs.docker.com/get-started/docker-concepts/building-images/build-tag-and-publish-an-image/)
  - [Docker Image Tagging Best Practices](https://medium.com/@nirmalkushwah08/docker-image-tagging-strategy-4aa886fb4fcc)
  - [Semantic Versioning](https://semver.org/)

## 9. Running Containers

The `docker run` command creates and starts containers from images in one step. It combines `docker create` and `docker start` operations, allowing you to execute applications in isolated environments with various configuration options like port mapping, volu…

  - [Docker Run](https://docs.docker.com/engine/reference/commandline/run/)
  - [Docker Containers](https://docs.docker.com/engine/reference/commandline/container/)
  - [Docker Exec](https://docs.docker.com/engine/reference/commandline/exec/)
  - [Docker Stop](https://docs.docker.com/engine/reference/commandline/stop/)

- **Runtime Configuration Options**
  - Docker runtime configuration options give you powerful control over your containers' environments. By tweaking resource limits, network settings, security profiles, and logging dr…
  - [Docker Documentation](https://docs.docker.com/engine/reference/run/)
  - [Docker Runtime Arguments](https://galea.medium.com/docker-runtime-arguments-604593479f45)
- **Docker Compose** `(layout)`
  - Docker Compose is a tool for defining and running multi-container applications using a YAML file (`docker-compose.yml`). It describes application services, networks, and volumes,…
  - [Docker Compose documentation](https://docs.docker.com/compose/)
  - [Curated Docker Compose Samples](https://github.com/docker/awesome-compose?tab=readme-ov-file)
  - [Docker Compose: Run an App + Database with One Command (Hands-on)](https://prepare.sh/tutorial/docker-compose-run-an-app-database-with-one-command)
  - +1 more
- **Running Containers** `(layout)`
  - The `docker run` command creates and starts a new container from a specified image. It combines `docker create` and `docker start` operations, offering a range of options to custo…
  - [Docker Run](https://docs.docker.com/engine/reference/commandline/run/)
  - [Docker Run Flags Explained: -p, -e, --name, logs & exec (Hands-on)](https://prepare.sh/tutorial/docker-run-flags-explained-p-e-name-logs-exec)

## 10. Container Security

Container security encompasses a broad set of practices and tools aimed at protecting containerized applications from development through deployment and runtime. It involves securing the container image, ensuring that only trusted and non-vulnerable code is u…

  - [Docker Security](https://docs.docker.com/engine/security/)
  - [Kubernetes Security Best Practices](https://www.aquasec.com/cloud-native-academy/kubernetes-in-production/kubernetes-security-best-practices-10-steps-to-securing-k8s/)
  - [Container Security Labs: Privileged Containers, Daemon Exposure, Image Layers](https://ransomleak.com/catalogue/cloud-security/)

- **Image Security**
  - Image security is a crucial aspect of deploying Docker containers in your environment. Ensuring the images you use are secure, up to date, and free of vulnerabilities is essential…
  - [Docker Content Trust](https://docs.docker.com/engine/security/trust/content_trust/)
  - [Docker Hub](https://hub.docker.com/)
  - [Secrets in Image Layers: Hands-on Exercise](https://ransomleak.com/exercises/secrets-in-image-layers/)
  - +1 more
- **Runtime Security**
  - Runtime security in Docker focuses on ensuring the safety and integrity of containers during their execution, safeguarding against vulnerabilities and malicious activities that co…
  - [Docker Security](https://docs.docker.com/engine/security/)
  - [Docker Security Best Practices](https://docs.docker.com/build/building/best-practices/)
  - [Privileged Containers: Hands-on Escape Exercise](https://ransomleak.com/exercises/privileged-containers/)

## 11. Docker CLI

The Docker Command Line Interface (CLI) is a powerful tool used to interact with the Docker engine, enabling developers and operators to build, manage, and troubleshoot containers and related resources. With a wide range of commands, the Docker CLI provides c…

  - [Docker CLI](https://docs.docker.com/reference/cli/docker/)
  - [Docker Compose](https://docs.docker.com/compose/)

- **Docker Images**
  - Docker images are lightweight, standalone packages containing everything needed to run software: application code, runtime, libraries, and system tools. Built in layers for effici…
  - [What's the Difference Between Docker Images and Containers?](https://aws.amazon.com/compare/the-difference-between-docker-images-and-containers/)
  - [What is an image?](https://www.youtube.com/watch?v=NyvT9REqLe4)
- **Containers**
  - Containers are isolated, lightweight environments that run applications using a shared operating system kernel, ensuring consistency and portability across different computing env…
  - [Docker CLI Commands](https://docs.docker.com/engine/reference/commandline/cli/)
  - [Docker CLI Commands Cheat Sheet](https://docs.docker.com/get-started/docker_cheatsheet.pdf)
- **Docker Volumes** `(layout)`
  - Docker volumes are persistent storage solutions used to manage and store data outside the container's filesystem, ensuring data remains intact even if the container is deleted or…
  - [Docker Volumes](https://docs.docker.com/storage/volumes/)
  - [Docker Volume Commands](https://docs.docker.com/engine/reference/commandline/volume/)
- **Docker Networks**
  - Docker networks enable containers to communicate with each other and with external systems, providing the necessary connectivity for microservices architectures. By default, Docke…
  - [Docker Networks](https://docs.docker.com/network/)
  - [Docker Network Commands](https://docs.docker.com/engine/reference/commandline/network/)
  - [Docker Networking Explained: Connect Containers by Name (Hands-on)](https://prepare.sh/tutorial/docker-networking-explained-connect-containers-by-name)
  - +1 more

## 12. Networking

*No subtopics.*

## 13. Developer Experience

Docker significantly enhances the developer experience by providing a consistent, isolated environment for building, testing, and running applications, eliminating the “it works on my machine” problem. With Docker, developers can package their applications an…

  - [Docker Developer Experience](https://www.docker.com/blog/cto-chat-overcoming-the-developer-experience-gap-feat-redmonk-flow-io/)
  - [Developer Experience Wishlist - Docker](https://courses.devopsdirective.com/docker-beginner-to-pro/lessons/11-development-workflow/00-devx-wishlist#key-devx-features)

- **Hot Reloading in Docker**
  - Even though we can speed up the image building with layer caching enable, we don't want to have to rebuild our container image with every code change. Instead, we want the state o…
  - [Hot Reloading - Docker](https://courses.devopsdirective.com/docker-beginner-to-pro/lessons/11-development-workflow/01-hot-reloading)
- **Debuggers in Docker**
  - In order to make developing with containers competitive with developing locally, we need the ability to run and attach to debuggers inside the container.
  - [Docker Buildx Debug](https://docs.docker.com/reference/cli/docker/buildx/debug/)
  - [Debuggers in Docker](https://courses.devopsdirective.com/docker-beginner-to-pro/lessons/11-development-workflow/02-debug-and-test)
- **Tests**
  - We want to run tests in an environment as similar as possible to production, so it only makes sense to do so inside of our containers! This can include unit tests, integration tes…
  - [Running Tests - Docker](https://courses.devopsdirective.com/docker-beginner-to-pro/lessons/11-development-workflow/03-tests)
- **Continuous Integration (CI)**
  - Continuous integration is the idea of executing some actions (for example build, test, etc...) automatically as you push code to your version control system. For containers, there…
  - [Continuous Integration - Docker](https://courses.devopsdirective.com/docker-beginner-to-pro/lessons/11-development-workflow/04-continuous-integration-github-actions)

## 14. Deploying Containers

Deploying containers is a crucial step in using Docker and containerization to manage applications more efficiently, easily scale, and ensure consistent performance across environments. This topic will give you an overview of how to deploy Docker containers t…

  - [Docker Compose](https://docs.docker.com/compose/)
  - [Docker Swarm](https://docs.docker.com/engine/swarm/)

- **Nomad: Deploying Containers**
  - Nomad is a cluster manager and scheduler that enables you to deploy, manage and scale your containerized applications. It automatically handles node failures, resource allocation,…
  - [Nomad Documentation](https://www.nomadproject.io/docs)
- **Docker Swarm**
  - Docker Swarm is Docker’s native container orchestration tool that allows users to deploy, manage, and scale containers across a cluster of Docker hosts. By transforming a group of…
  - [Docker Swarm](https://docs.docker.com/engine/swarm/)
- **Kubernetes**
  - Kubernetes is an open-source container orchestration platform designed to automate the deployment, scaling, and management of containerized applications. It provides a robust fram…
  - [Kubernetes](https://kubernetes.io/)
  - [Docker Swarm](https://docs.docker.com/engine/swarm/)
- **PaaS Options for Deploying Containers**
  - Platform-as-a-Service (PaaS) options for deploying containers provide a simplified and managed environment where developers can build, deploy, and scale containerized applications…
  - [PaaS Options for Deploying Containers](https://www.docker.com/resources/what-container/#paas-options)
  - [Azure Container Instances](https://azure.microsoft.com/en-us/services/container-instances/)
  - [Google Cloud Run](https://cloud.google.com/run)
  - +2 more
