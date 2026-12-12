# Terraform Roadmap

**Track:** `terraform`
**Type:** skill
**Source stats:** 110 content boxes, 73 content edges, 20 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction

Terraform is a powerful tool designed by HashiCorp that helps you set up, manage, and update infrastructure safely and efficiently across various cloud providers. Think of it as a way to define your cloud resources—like servers, storage, and networks—using a…

  - [Terraform Website](https://www.terraform.io/)
  - [Terraform Documentation](https://developer.hashicorp.com/terraform)
  - [Terraform Backend: How it Works and How to Configure it](https://roadmap.sh/terraform/backend)
  - [Terraform for Beginners](https://www.youtube.com/watch?v=SLB_c_ayRMo)

- **What is Infrastructure as Code?**
  - Infrastructure as Code (IaC) is a practice in DevOps and cloud computing that involves managing and provisioning computing infrastructure through machine-readable configuration fi…
  - [What Is It? Why Is It Important?](https://www.hashicorp.com/resources/what-is-infrastructure-as-code)
  - [What is Infrastructure as Code?](https://www.redhat.com/en/topics/automation/what-is-infrastructure-as-code-iac)
  - [What is Infrastructure as Code?](https://www.youtube.com/watch?v=zWw2wuiKd5o)
- **What is Terraform?**
  - Terraform is a powerful tool designed by HashiCorp that helps you set up, manage, and update infrastructure safely and efficiently across various cloud providers. Think of it as a…
  - [What is Terraform?](https://developer.hashicorp.com/terraform/intro#what-is-terraform)
  - [What is Terraform?](https://www.varonis.com/blog/what-is-terraform)
  - [What is Terraform? Terraform Explained in 2 Minutes](https://www.youtube.com/watch?v=lIaUz2GAqEQ)
- **Benefits of Terraform**
  - Terraform is used to automate the provisioning of cloud resources, manage multi-cloud environments from a single workflow, and enforce consistent infrastructure configurations acr…
  - [Use Cases of Terraform](https://developer.hashicorp.com/terraform/intro/use-cases#use-cases)
  - [9 Terraform Use Cases for Your Infrastructure as Code](https://spacelift.io/blog/terraform-use-cases)
  - [What are the Benefits of Using Terraform?](https://www.youtube.com/watch?v=0M4IvedbLJ4)
- **CaC vs IaC**
  - Configuration as Code (CaC) refers to managing the configuration of existing systems, such as installing software or setting up services on a server. Infrastructure as Code (IaC)…
  - [IaC vs CaC](https://medium.com/@cloudhacks_/infrastructure-as-code-iac-vs-configuration-as-code-cac-unraveling-the-differences-24fbce05ae25)
  - [Ansible vs. Terraform: What's the difference?](https://www.youtube.com/watch?v=rx4Uh3jv1cA)
- **Installing Terraform**
  - To install Terraform, you need to download the appropriate package for your operating system from the official Terraform website. After downloading, unzip the package and move the…
  - [Install Terraform](https://developer.hashicorp.com/terraform/install)
  - [Installing Terraform CLI](https://developer.hashicorp.com/terraform/tutorials/aws-get-started/install-cli)
  - [Install Terraform on Ubuntu](https://www.youtube.com/watch?v=LM3RLgNu7tU)
  - +2 more

## 2. HashiCorp Configuration Language (HCL)

HashiCorp Configuration Language (HCL) is a configuration language built by HashiCorp that is used for configuring products in the HashiCorp ecosystem. With its human-readable style, HCL is designed to strike a balance between a generic configuration language…

  - [Terraform Language Documentation](https://developer.hashicorp.com/terraform/language)
  - [HCL Repository](https://github.com/hashicorp/hcl)

- **What is HCL?**
  - HCL (HashiCorp Configuration Language) is a structured configuration language designed to be easy for people to read and write. Terraform uses HCL in `.tf` files to describe infra…
  - [Syntax - Configuration Language | Terraform](https://developer.hashicorp.com/terraform/language/syntax/configuration)
  - [hashicorp/hcl](https://github.com/hashicorp/hcl)
- **Basic Syntax**
  - The Basic Syntax of HashiCorp Configuration Language (HCL) includes defining blocks, attributes, and expressions. Blocks are fundamental units like `resource`, `module`, and `prov…
  - [HCL Native Syntax Specification](https://github.com/hashicorp/hcl/blob/main/hclsyntax/spec.md)

## 3. Project Initialization

Project initialization in Terraform involves setting up the necessary configuration files and directory structure for managing infrastructure as code. The `terraform init` command is crucial in this process, as it initializes the working directory, downloads…

  - [Init Command](https://developer.hashicorp.com/terraform/cli/commands/init)
  - [Initialize Terraform Configuration](https://developer.hashicorp.com/terraform/tutorials/cli/init)
  - [Terraform Init](https://spacelift.io/blog/terraform-init)
  - [Learn Terraform: The Init Command](https://www.youtube.com/watch?v=82lsMLqWjS4)

- **Input Variables** `(layout)`
  - Terraform input variables are parameters for modules, declared using variable blocks. They support multiple data types, default values, and descriptions. Users provide values when…
  - [Define Input Variables](https://developer.hashicorp.com/terraform/tutorials/aws-get-started/aws-variables)
  - [Terraform Input and Output Variables Explained](https://kodekloud.com/blog/terraform-variables-explained/)
  - [Terraform Basics: Input Variables](https://www.youtube.com/watch%3Fv%3D2f65JhfYmIo)
- **Type Constraints** `(layout)`
  - Terraform variable type constraints specify allowed data types for input variables. They include primitive types (string, number, bool), complex types (list, set, map, object), an…
  - [Variable Type Constraints](https://developer.hashicorp.com/terraform/language/expressions/type-constraints)
  - [Terraform Type Constraints](https://www.youtube.com/watch?v=hNZiZEQfV4Q)

## 4. Providers

Terraform Providers are plugins that enable interaction with various external APIs. They manage the lifecycle of resources by defining resource types and data sources. Each provider requires configuration, typically including authentication details and endpoi…

  - [Providers Documentation](https://developer.hashicorp.com/terraform/language/providers#providers)
  - [Understanding Terraform Providers](https://docs.aws.amazon.com/prescriptive-guidance/latest/getting-started-terraform/providers.html)
  - [What are terraform providers and how to use them?](https://www.youtube.com/watch?v=Kd7ddHBR2ec)

- **Terraform Registry**
  - The Terraform Registry is a centralized repository for discovering, sharing, and using Terraform modules and providers. It allows users to browse and download pre-built configurat…
  - [Terraform Registry](https://registry.terraform.io/)
  - [Terraform Registry Guide](https://spacelift.io/blog/terraform-registry)
  - [Terraform Registry Providers and Modules](https://www.youtube.com/watch?v=q4VdvS8aXnc)
- **Configuring Providers**
  - Configuring providers in Terraform involves specifying the required provider in the `provider` block within your Terraform configuration files. This block includes settings such a…
  - [Providers Overview](https://developer.hashicorp.com/terraform/language/providers#providers)
  - [How To Use Terraform Providers](https://www.env0.com/blog/how-to-use-terraform-providers)
- **Versions**
  - Specifying provider versions in Terraform ensures consistent and predictable behavior across different environments. Instead of using the `version` meta-argument within the provid…
  - [Requiring Providers](https://developer.hashicorp.com/terraform/language/providers/requirements#requiring-providers)

## 5. Resources

Resources represent components of your infrastructure such as Virtual Machines, Storage Buckets, Databases or Virtual Private Clouds. Access to provider resources comes after successful project initialization after declaring your desired providers.

  - [Resource Blocks](https://developer.hashicorp.com/terraform/language/resources/syntax)
  - [Define Infrastructure With Terraform Resources](https://developer.hashicorp.com/terraform/tutorials/configuration-language/resource)

- **Resource Behavior**
  - When Terraform applies a configuration, it determines what actions to take for each resource based on the difference between the desired state and the current state. Resources can…
  - [Behaviour](https://developer.hashicorp.com/terraform/language/resources/behavior)
  - [Terraform Resource Syntax, Behavior and State](https://terraformguru.com/terraform-certification-using-azure-cloud/09-Resource-Syntax-and-Behavior/)
- **Resource Lifecycle**
  - The lifecycle meta-argument controls how Terraform manages a resource across plan and apply operations. Common settings include `create_before_destroy`, which ensures a replacemen…
  - [How Terraform Applies a Configuration](https://developer.hashicorp.com/terraform/language/resources/behavior#how-terraform-applies-a-configuration)
  - [The lifecycle Meta-Argument](https://developer.hashicorp.com/terraform/language/meta-arguments/lifecycle)
  - [@Article@Terraform Resource Lifecycle Meta-Argument](https://spacelift.io/blog/terraform-resource-lifecycle)
- **Meta Arguments**
  - Meta-arguments are special arguments available on any resource block that change how Terraform handles that resource. They are not specific to a provider and are built into Terraf…
  - [Meta Arguments in Terraform](https://muditmathur121.medium.com/meta-arguments-in-terraform-aaaa6e3734e6)
  - [Terraform Meta-Arguments](https://www.devopsschool.com/blog/terraform-tutorials-meta-arguments/)
  - [Resource Meta Arguments](https://www.youtube.com/watch?v=7JraLCfroyE)
- **Sensitive Data** `(layout)`
  - Terraform state may contain sensitive data such as passwords, private keys, and tokens returned by provider APIs. State files should be stored securely, with access restricted to…
  - [Sensitive data in state](https://developer.hashicorp.com/terraform/language/state/sensitive-data)
  - [Handling Sensitive Values in State](https://developer.hashicorp.com/terraform/plugin/best-practices/sensitive-state)
  - [Terraform — Protecting Sensitive Data](https://www.youtube.com/watch?v=yLc1YkB7DFo)
- **Versioning** `(layout)`
  - State files can be versioned using backends that support versioning, such as S3 with versioning enabled. Keeping a history of state versions allows you to roll back to a previous…
  - [State Versions API](https://developer.hashicorp.com/terraform/cloud-docs/api-docs/state-versions)
- **Splitting State Files** `(layout)`
  - Large Terraform configurations can be split into multiple state files by organizing resources into separate workspaces or root modules. This reduces the blast radius of plan and a…
  - [How to split state files](https://support.hashicorp.com/hc/en-us/articles/7955227415059-How-to-Split-State-Files)
  - [Introducing terraform-state-split](https://www.shebanglabs.io/moving-terraform-resources-between-different-states/)
  - [Organizing Terraform with multiple states](https://www.youtube.com/watch?v=5TfgdKXr45I)
- **Import Existing Resources** `(layout)`
  - `terraform import` brings existing infrastructure resources under Terraform management by adding them to the state file. After importing, the configuration must be written manuall…
  - [Terraform import command](https://developer.hashicorp.com/terraform/cli/import)
  - [Terraform Import: What it is and how to use it](https://terrateam.io/blog/terraform-import)
  - [Exploring the Import Block in Terraform 1.5](https://www.youtube.com/watch?v=znfh_00EDZ0)

## 6. Variables

Terraform uses variables to make configurations more flexible and reusable. Variables can be declared in `.tf` files and assigned values through various methods, including default values, command-line flags, environment variables, or separate `.tfvars` files.…

  - [Input Variables](https://developer.hashicorp.com/terraform/language/values/variables)
  - [How To Use Terraform Variables](https://spacelift.io/blog/how-to-use-terraform-variables)
  - [Learn How to Use Terraform Variable](https://www.youtube.com/watch?v=oArutYYvQ_Y)

- **Variable Definition File**
  - A Terraform `variables.tf` file centralizes input variable declarations for a module or configuration. It typically contains multiple variable blocks, each defining a single input…
  - [Parameterize Your Configuration](https://developer.hashicorp.com/terraform/tutorials/configuration-language/variables#parameterize-your-configuration)
  - [You should be using tfvars vs variables in Terraform](https://www.youtube.com/watch?v=BHWM4D2GJvI)
- **Local Values**
  - Local values can be understood as a name assigned to any expression to use it multiple times directly by the name in your terraform module. Local values are referred to as locals…
  - [Local Values](https://developer.hashicorp.com/terraform/language/values/locals)
  - [Terraform Locals](https://spacelift.io/blog/terraform-locals)
- **Environment Variables** `(layout)`
  - Environment variables can be used to customize various aspects of Terraform. You can set these variables to change the default behaviour of terraform such as increase verbosity, u…
  - [Environment Variables](https://developer.hashicorp.com/terraform/cli/config/environment-variables)
- **Validation Rules** `(layout)`
  - Validation rules can be used to specify custom validations to a variable. The motive of adding validation rules is to make the variable comply with the rules. The validation rules…
  - [Custom Validation Rules](https://developer.hashicorp.com/terraform/language/values/variables#custom-validation-rules)

## 7. Outputs

Terraform outputs expose selected values from a configuration or module, making them accessible to users or other modules. Defined in output blocks, typically in an `outputs.tf` file, they can reference resource attributes or other computed values. Outputs ar…

  - [Output Values](https://developer.hashicorp.com/terraform/language/values/outputs)
  - [Terraform Output Values](https://spacelift.io/blog/terraform-output)
  - [Learn Terraform Outputs in 4 Minutes](https://www.youtube.com/watch?v=i-Ky1Tut_2I)

- **Output Syntax** `(layout)`
  - An output block requires a `value` argument that specifies what to expose. Optional arguments include `description` for documentation, `sensitive` to redact the value, and `depend…
  - [Hashicorp Output Tutorial](https://developer.hashicorp.com/terraform/tutorials/configuration-language/outputs)
  - [Declaring an Output Value](https://developer.hashicorp.com/terraform/language/values/outputs#declaring-an-output-value)
  - [Terraform Output Values : Complete Guide & Examples](https://spacelift.io/blog/terraform-output)
  - +1 more
- **Sensitive Outputs** `(layout)`
  - Marking an output as sensitive tells Terraform to redact its value from CLI output and logs. The value is still stored in state and can be accessed programmatically. This is commo…
  - [Suppressing values in CLI output](https://developer.hashicorp.com/terraform/language/values/outputs#sensitive-suppressing-values-in-cli-output)
  - [How to output sensitive data in Terraform](https://support.hashicorp.com/hc/en-us/articles/5175257151891-How-to-output-sensitive-data-with-Terraform)
- **Preconditions**
  - Terraform preconditions are declarative checks within resource or data blocks that validate configuration or state before Terraform attempts to create or modify resources. They us…
  - [Custom Condition Checks](https://developer.hashicorp.com/terraform/language/values/outputs#custom-condition-checks)
  - [Using Precondition and Post-condition Blocks in Terraform](https://www.youtube.com/watch?v=55ZLu8tSnvk)

## 8. Format & Validate

Terraform provides built-in commands for formatting and validating configuration files before deployment. These commands help maintain consistent style and catch configuration errors early, before a plan or apply is attempted.

  - [Terraform Validate - Documentation](https://developer.hashicorp.com/terraform/cli/commands/validate)
  - [Terraform Format - Documentation](https://developer.hashicorp.com/terraform/cli/commands/fmt)
  - [Validate, format, lint, secure, and test Terraform IaC](https://tech.aabouzaid.com/2020/04/validate-format-lint-and-test-terraform-iac-ci.html)
  - [Terraform Validate Command – Validate Configuration Locally](https://spacelift.io/blog/terraform-validate)

- **terraform fmt**
  - `terraform fmt` rewrites Terraform configuration files to the canonical format and style defined by HashiCorp. It adjusts indentation, alignment, and spacing. Running it regularly…
  - [Terraform fmt Documentation](https://developer.hashicorp.com/terraform/cli/commands/fmt)
  - [Using Terraform fmt Command to Format Your Terraform Code](https://spacelift.io/blog/terraform-fmt)
  - [How to auto-format Terraform code](https://www.youtube.com/watch?v=kZX3KLOZvhY)
- **terraform validate**
  - The validate command helps you make sure your Terraform code is syntactically correct before you deploy. This helps you to prevent misconfiguration due to missing attributes or in…
  - [Terraform Validate Examples](https://www.env0.com/blog/terraform-validate-command-practical-examples-and-best-practices)
- **TFLint**
  - TFLint is a Terraform linter that goes beyond the checks provided by `terraform validate`. It detects errors specific to provider APIs, such as invalid instance types or unsupport…
  - [TFLint Documentation](https://github.com/terraform-linters/tflint)
  - [What is TFLint and How to Lint Your Terraform Code](https://spacelift.io/blog/what-is-tflint)
  - [Quick Tech - TFLint](https://www.youtube.com/watch?v=-BKWpI4Olpw)

## 9. Deployment

Deployment refers to the process of applying a configuration to create or update infrastructure. The typical workflow involves running `terraform plan` to preview changes and `terraform apply` to execute them. Understanding what happens during these steps is…

  - [The Core Terraform Workflow](https://developer.hashicorp.com/terraform/intro/core-workflow)

- **terraform plan** `(layout)`
  - `terraform plan` computes the difference between the current state and the desired configuration and displays the actions Terraform would take. It does not make any changes to inf…
  - [Create a Terraform plan](https://developer.hashicorp.com/terraform/tutorials/cli/plan)
  - [Terraform Plan Documentation](https://developer.hashicorp.com/terraform/cli/commands/plan)
  - [Terraform plan command and how it works](https://spacelift.io/blog/terraform-plan)
  - +1 more
- **terraform apply**
  - `terraform apply` is the command used to implement the changes defined in your Terraform configuration files. It creates, updates, or deletes the specified infrastructure resource…
  - [Apply Terraform configuration](https://developer.hashicorp.com/terraform/tutorials/cli/apply)
  - [Terraform Apply Documentation](https://developer.hashicorp.com/terraform/cli/commands/apply)
  - [Terraform Apply Command: Options, Examples and Best Practices](https://www.env0.com/blog/terraform-apply-guide-command-options-and-examples)

## 10. Clean Up

Cleaning up Terraform-managed infrastructure means removing resources that are no longer needed. Terraform provides a command to destroy all resources in the current workspace, and understanding when and how to use it safely is an important part of the infras…

  - [How to Destroy Terraform Resources](https://spacelift.io/blog/how-to-destroy-terraform-resources)

- **terraform destroy**
  - `terraform destroy` removes all resources managed by the current configuration. It is the equivalent of running `terraform apply` with every resource marked for deletion. Like app…
  - [Destroy infrastructure](https://developer.hashicorp.com/terraform/tutorials/aws-get-started/aws-destroy)
  - [Terraform Destroy Documentation](https://developer.hashicorp.com/terraform/cli/commands/destroy)
  - [How to destroy Terraform resources](https://spacelift.io/blog/how-to-destroy-terraform-resources)

## 11. State

Terraform state is a file that records the current status of managed infrastructure. It maps resources in the configuration to real-world objects and stores attribute values returned by the provider after creation. State is used to compute diffs during planni…

  - [State](https://developer.hashicorp.com/terraform/language/state)
  - [Purpose of Terraform state](https://developer.hashicorp.com/terraform/language/state/purpose)
  - [Managing Terraform state files](https://www.youtube.com/watch?v=UDBVCzg2IRo)

- **State Locking** `(layout)`
  - State locking prevents two Terraform operations from modifying state at the same time. When supported by the backend, Terraform acquires a lock before writing to state and release…
  - [State - Locking](https://developer.hashicorp.com/terraform/language/state/locking)
  - [State Storage and Locking](https://developer.hashicorp.com/terraform/language/state/backends)
  - [Terraform - State locking](https://www.youtube.com/watch?v=QdDCUpggmrw)
- **Remote State**
  - Remote state stores the Terraform state file in a shared, remote backend such as S3, Azure Blob Storage, or Terraform Cloud. This allows multiple team members to work with the sam…
  - [Remote state](https://developer.hashicorp.com/terraform/language/state/remote)
  - [The terraform_remote_state Data Source](https://developer.hashicorp.com/terraform/language/state/remote-state-data)
  - [Terraform remote state backends explained](https://www.youtube.com/watch?v=jSoMQCBxp7E)

## 12. Best Practices for State

State should never be stored in version control, as it may contain sensitive values and is not designed for manual editing. Use a remote backend with locking and versioning enabled. Keep state files small by splitting large configurations into smaller modules…

  - [Managing Terraform State – Best Practices & Examples](https://spacelift.io/blog/terraform-state)
  - [Best Practices for Terraform State File Management](https://www.cloudthat.com/resources/blog/best-practices-for-terraform-state-file-management)
  - [Managing Terraform State Files - What are your options?](https://www.youtube.com/watch?v=keiIyarEKf8)

- **count** `(layout)`
  - The `count` meta-argument creates multiple instances of a resource or module from a single block. It accepts a whole number, and each instance is identified by an index starting a…
  - [Terraform Docs - count](https://developer.hashicorp.com/terraform/language/meta-arguments/count)
  - [Terraform by Example - count](https://www.terraformbyexample.com/count)
  - [Conditional blocks in Terraform using count](https://www.youtube.com/watch?v=RVoIqWkN_gI)
- **for_each** `(layout)`
  - The `for_each` meta-argument creates one instance of a resource or module for each item in a map or set of strings. Each instance is keyed by the map key or set value, making it e…
  - [Terraform Docs - for_each](https://developer.hashicorp.com/terraform/language/meta-arguments/for_each)
  - [Terraform by Example - for_each](https://www.terraformbyexample.com/for_each)
  - [Terraform for loops](https://www.youtube.com/watch?v=4qO7WK6D3cA)
- **provider** `(layout)`
  - The `provider` meta-argument assigns a specific provider configuration to a resource when multiple configurations of the same provider exist. This is common when managing resource…
  - [Terraform Docs - provider](https://developer.hashicorp.com/terraform/language/meta-arguments/resource-provider)
  - [Terraform by Example - provider](https://www.terraformbyexample.com/providers/)
- **lifecycle** `(layout)`
  - The `lifecycle` block inside a resource configures how Terraform handles creation, updates, and deletion of that resource. It supports arguments like `create_before_destroy`, `pre…
  - [Terraform Docs - lifecycle](https://developer.hashicorp.com/terraform/language/meta-arguments/lifecycle)
  - [Terraform Resource Lifecycle](https://spacelift.io/blog/terraform-resource-lifecycle)
  - [Understanding the Lifecycle Block](https://dev.to/pwd9000/terraform-understanding-the-lifecycle-block-4f6e)

## 13. Inspect / Modify State

Terraform provides a set of commands for inspecting and modifying state directly. These are advanced operations used to fix drift, remove orphaned resources, or manually adjust state when normal plan and apply workflows are insufficient.

  - [Inspecting State](https://developer.hashicorp.com/terraform/cli/state/inspect)
  - [How to Manage Terraform State: A Step-by-Step Guide](https://meriemterki.medium.com/how-to-manage-terraform-state-a-step-by-step-guide-b615bd6ee0de)

- **graph** `(layout)`
  - `terraform graph` outputs a visual representation of the dependency graph for the current configuration or plan. The output is in DOT format, which can be rendered with tools like…
  - [graph command](https://developer.hashicorp.com/terraform/cli/commands/graph)
  - [Graphviz](https://gitlab.com/graphviz/graphviz)
  - [How to Generate Images with Terraform Graph Command](https://spacelift.io/blog/terraform-graph)
  - +1 more
- **show** `(layout)`
  - `terraform show` displays a human-readable representation of the current state or a saved plan file. It is useful for reviewing what Terraform currently knows about managed resour…
  - [Terraform show](https://developer.hashicorp.com/terraform/cli/commands/show)
  - [Terraform state show](https://developer.hashicorp.com/terraform/cli/commands/state/show)
- **list** `(layout)`
  - `terraform state list` prints the addresses of all resources tracked in the current state. It is a quick way to see what Terraform is managing and to find the exact resource addre…
  - [Terraform State List](https://developer.hashicorp.com/terraform/cli/commands/state/list)
- **output** `(layout)`
  - `terraform output` displays the values of outputs defined in the configuration. Without arguments it shows all outputs; a specific output name can be passed to retrieve a single v…
  - [Terraform output command](https://developer.hashicorp.com/terraform/cli/commands/output)
  - [Terraform output](https://learning-ocean.com/tutorials/terraform/terraform-output/)
- **rm** `(layout)`
  - `terraform state rm` removes one or more resources from the state file without destroying the actual infrastructure. This is used when you want Terraform to stop managing a resour…
  - [Terraform rm command](https://developer.hashicorp.com/terraform/cli/commands/state/rm)
  - [Terraform State Rm: How to Remove a Resource From State File](https://spacelift.io/blog/terraform-state-rm)
  - [How to remove resource from Terraform state file | terraform state rm example](https://www.youtube.com/watch?v=uK__Ls6an1c)
- **mv** `(layout)`
  - `terraform state mv` moves a resource address from one location to another within the state file. It is used when refactoring configurations, such as renaming a resource or moving…
  - [Terraform State mv](https://developer.hashicorp.com/terraform/cli/commands/state/mv)
  - [Moving Resources](https://developer.hashicorp.com/terraform/cli/state/move)
  - [Terraform — Terraform State MV](https://www.youtube.com/watch?v=i10IMXn3l0o)

## 14. Modules

Modules are reusable packages of Terraform configuration that group related resources together. They allow you to abstract and share infrastructure patterns across projects and teams. Every Terraform configuration is technically a module; the directory you ru…

  - [Modules Overview - Configuration Language | Terraform](https://developer.hashicorp.com/terraform/language/modules)
  - [Modules - Terraform Registry](https://registry.terraform.io/browse/modules)

- **Root vs Child Modules**
  - The root module is the working directory where Terraform is invoked. Child modules are called from the root module or from other modules using a `module` block. Child modules can…
  - [The root module](https://developer.hashicorp.com/terraform/language/modules#the-root-module)
  - [Child modules](https://developer.hashicorp.com/terraform/language/modules#child-modules)
  - [What is the difference between Terraform "Module" and "Child Module"](https://stackoverflow.com/questions/77671412/what-is-the-difference-between-terraform-module-and-child-module)
- **Published Modules Usage** `(layout)`
  - Published modules are pre-built, versioned modules available on the Terraform Registry. They can be referenced directly in a `module` block using a registry source address and ver…
  - [Publishing Modules](https://developer.hashicorp.com/terraform/registry/modules/publish)
  - [Terraform Registry - Modules](https://registry.terraform.io/browse/modules)
  - [Terraform - Publish modules](https://www.youtube.com/watch?v=9vBp1D3myH8)
- **Creating Local Modules** `(layout)`
  - Local modules are directories containing Terraform configuration files that are referenced using a relative file path in a `module` block. They allow you to break a large configur…
  - [Build and use a local module](https://developer.hashicorp.com/terraform/tutorials/modules/module-create)
  - [How to create reusable infrastructure with Terraform modules](https://blog.gruntwork.io/how-to-create-reusable-infrastructure-with-terraform-modules-25526d65f73d)
  - [Creating a module in Terraform](https://www.youtube.com/watch?v=OeL2AlsdNaQ)
- **Inputs / Outputs** `(layout)`
  - Modules accept input values through declared variables and expose results through declared outputs. The calling module passes values for each required variable and can reference t…
  - [Accessing Module Output Values](https://developer.hashicorp.com/terraform/language/modules/syntax#accessing-module-output-values)
- **Modules Best Practices** `(layout)`
  - Modules should be focused on a single concern and avoid hardcoding values that callers need to control. Always declare types for input variables and provide descriptions. Version-…
  - [Module Best Practices](https://developer.hashicorp.com/terraform/tutorials/modules/module#module-best-practices)
  - [Terraform Modules Guide: Best Practices & Examples](https://www.env0.com/blog/terraform-modules)
  - [Best practices for modularizing a Terraform project | PlatformCon 2023](https://www.youtube.com/watch?v=byzwaTng3ac)

## 15. Provisioners

Provisioners run scripts or commands on local or remote machines as part of resource creation or destruction. They are a last resort for handling bootstrapping or configuration tasks that cannot be done through the provider API. HashiCorp recommends using pur…

  - [Provisioners - Terraform](https://developer.hashicorp.com/terraform/language/resources/provisioners/syntax)

- **When to Use?**
  - Provisioners are appropriate when no provider resource or data source can accomplish the required task and the action must happen at resource creation or destruction time. Common…
  - [Why You should Use Terraform Provisioners as a Final Option](https://thomasthornton.cloud/2023/05/11/my-thoughts-on-why-you-should-use-terraform-provisioners-as-a-final-option/)
  - [Why Terraform Provisioners Are The Last Resort?](https://k21academy.com/terraform-iac/terraform-provisioners/)
- **Creation / Destroy Time**
  - Provisioners run either at creation time, after the resource is created, or at destroy time, before the resource is deleted. Creation-time provisioners bootstrap resources, while…
  - [Creation Time Provisioners](https://developer.hashicorp.com/terraform/language/resources/provisioners/syntax#creation-time-provisioners)
  - [Destroy Time Provisioners](https://developer.hashicorp.com/terraform/language/resources/provisioners/syntax#destroy-time-provisioners)
  - [How to: Terraform destroy time provisioners](https://support.hashicorp.com/hc/en-us/articles/11119084989587-How-to-Terraform-Destroy-time-Provisioners)
- **file provisioner**
  - The `file` provisioner copies files or directories from the machine running Terraform to a newly created remote resource. It requires a connection block specifying how to reach th…
  - [Terraform File Provisioner](https://developer.hashicorp.com/terraform/language/resources/provisioners/file)
  - [The File Provisioner](https://learning-ocean.com/tutorials/terraform/terraform-file-provisioner/)
- **local-exec provisioner**
  - The `local-exec` provisioner runs a command on the machine executing Terraform, not on the remote resource. It is used for tasks like triggering an external API, running a local s…
  - [local-exec Provisioner](https://developer.hashicorp.com/terraform/language/resources/provisioners/local-exec)
  - [Local-Exec Provisioner](https://learning-ocean.com/tutorials/terraform/terraform-local-exec-provisioner/)
  - [Terraform - Local exec](https://www.youtube.com/watch?v=2dVq8L2LBc0)
- **remote-exec provisioner**
  - The `remote-exec` provisioner runs commands on the remote resource after it is created. It connects over SSH or WinRM and executes a list of inline commands or a script file. It i…
  - [Remote-exec provisioner](https://developer.hashicorp.com/terraform/language/resources/provisioners/remote-exec)
  - [Terraform remote-exec provisioner](https://learning-ocean.com/tutorials/terraform/terraform-remote-exec-provisioner/)
  - [Terraform - remote-exec](https://www.youtube.com/watch?v=kjDXbGeLvRw)
- **Custom Provisioners**
  - Custom provisioners can be implemented using external programs that follow the Terraform provisioner plugin protocol. They allow teams to integrate specialized tooling into the Te…
  - [Terraform Provisioners](https://developer.hashicorp.com/terraform/language/resources/provisioners/syntax)
  - [Terraform Provisioners - Why you should avoid them](https://spacelift.io/blog/terraform-provisioners)

## 16. Data Sources

Data sources allow Terraform to read information from external systems or from resources not managed in the current configuration. A `data` block queries a provider for information at plan time and makes the result available as a reference. Common uses includ…

  - [Terraform data sources](https://developer.hashicorp.com/terraform/language/data-sources)
  - [Terraform Data Sources – How They Are Utilized](https://spacelift.io/blog/terraform-data-sources-how-they-are-utilised)
  - [Data Sources in Terraform](https://www.youtube.com/watch?v=Y92Q5nW5-5g)

*No subtopics.*

## 17. Template Files

Template files use the `templatefile` function to render a file with variable substitutions at plan time. The function takes a file path and a map of values and returns the rendered string. Template files are commonly used to generate user data scripts, confi…

  - [templatefile function](https://developer.hashicorp.com/terraform/language/functions/templatefile)
  - [What are Terraform templates?](https://spacelift.io/blog/terraform-templates)
  - [Using templatefile in Terraform](https://www.youtube.com/watch?v=cRYYFCekOIk)

*No subtopics.*

## 18. Workspaces

Workspaces allow multiple state files to exist for the same configuration, enabling the same code to manage separate environments such as development, staging, and production. The `terraform workspace` commands create, switch, and list workspaces. The current…

  - [Workspaces](https://developer.hashicorp.com/terraform/language/state/workspaces)
  - [What are Terraform workspaces?](https://spacelift.io/blog/terraform-workspaces)
  - [Structuring Repositories for Terraform Workspaces - Hashicorp](https://www.youtube.com/watch?v=IDLGpkRmDXg)

*No subtopics.*

## 19. CI / CD Integration

Integrating Terraform into a CI/CD pipeline automates infrastructure changes through the same review and deployment process used for application code. A typical pipeline runs `terraform fmt`, `terraform validate`, and `terraform plan` on pull requests, and `t…

- **GitHub Actions**
  - GitHub Actions can run Terraform commands as part of a workflow triggered by pull requests or pushes. Workflows are defined in YAML files and can use community actions from the Gi…
  - [GitHub Actions](https://docs.github.com/en/actions)
  - [Automate Terraform with GitHub Actions](https://developer.hashicorp.com/terraform/tutorials/automation/github-actions)
  - [setup-terraform](https://github.com/hashicorp/setup-terraform)
  - +1 more
- **Circle CI**
  - CircleCI can execute Terraform pipelines using orbs or custom job configurations. Jobs are defined in a `.circleci/config.yml` file and run in containers with the Terraform binary…
  - [Deploy Infrastructure with Terraform and CircleCI](https://developer.hashicorp.com/terraform/tutorials/automation/circle-ci)
  - [CircleCI Terraform Orb](https://circleci.com/developer/orbs/orb/circleci/terraform)
  - [How I deployed terraform resources with CircleCI](https://medium.com/nerd-for-tech/how-i-deployed-terraform-resources-with-circleci-628aa29ed514)
- **GitLab CI**
  - GitLab CI runs Terraform pipelines using `.gitlab-ci.yml` configuration files. GitLab provides a native Terraform integration with merge request widgets that display plan output d…
  - [Infrastructure as Code with Terraform and GitLab](https://docs.gitlab.com/ee/user/infrastructure/iac/)
  - [How to Implement GitLab CI/CD Pipeline with Terraform](https://spacelift.io/blog/gitlab-terraform)
  - [Automate deploying to AWS using Terraform with GitLab CICD pipeline](https://www.youtube.com/watch?v=oqOzM_WBqZc)
- **Jenkins**
  - Jenkins can orchestrate Terraform workflows using Pipeline scripts written in Groovy. The Terraform binary is installed on agents or provided via a tool configuration. Jenkins sup…
  - [Terraform with Jenkins – How to Manage Workflows](https://spacelift.io/blog/terraform-jenkins)
  - [How to Use Terraform and Jenkins to Automate Infrastructure Setup](https://www.youtube.com/watch?v=kIDiP3Unj7Y)

## 20. Testing

Testing Terraform configurations verifies that infrastructure behaves as expected before and after deployment. Testing strategies range from static analysis and unit tests on modules to integration and end-to-end tests that provision real infrastructure. A la…

- **Unit Testing**
  - Unit tests for Terraform validate individual modules in isolation, checking that inputs produce the expected plan output without provisioning real resources. The native `terraform…
  - [Integration or Unit Testing](https://developer.hashicorp.com/terraform/language/tests#integration-or-unit-testing)
  - [Terraform Unit Tests](https://www.hashicorp.com/blog/testing-hashicorp-terraform#unit-tests)
- **Contract Testing**
  - Contract testing verifies that the inputs and outputs of a module conform to a defined interface. It ensures that a module behaves predictably when called with specific values and…
  - [Terraform Contract Tests](https://www.hashicorp.com/blog/testing-hashicorp-terraform#contract-tests)
  - [Contract Testing: An Introduction and Guide](https://www.blazemeter.com/blog/contract-testing#:~:text=Contract%20testing%20focuses%20on%20verifying,services%20that%20rely%20on%20it.)
  - [Contract testing for microservices is a must!](https://www.youtube.com/watch?v=Fh8CqZtghQw)
- **Integration Testing**
  - Integration tests provision real infrastructure and verify that resources are created correctly and work together as expected. They are slower and more expensive than unit tests b…
  - [Integration Testing or Unit Testing](https://developer.hashicorp.com/terraform/language/tests#integration-or-unit-testing)
  - [Integration tests](https://www.hashicorp.com/blog/testing-hashicorp-terraform#integration-tests)
  - [Learn Terraform - Integration and End-to-End Testing](https://www.youtube.com/watch?v=gdcc1WBzMwY)
- **End to End Testing**
  - End-to-end tests validate an entire infrastructure stack by provisioning it, running checks against live endpoints or resources, and then tearing it down. These tests are the most…
  - [Getting Started: End to End Tests](https://tf2project.io/docs/getting-started/end-to-end-tests.html)
  - [End-to-end tests](https://www.hashicorp.com/blog/testing-hashicorp-terraform#end-to-end-tests)
  - [End To End Testing On Terraform With Terratest](https://www.youtube.com/watch?v=PlzL6Bv2fSA)
- **Testing Modules**
  - Testing modules involves validating their logic, variable handling, and output values in isolation before they are used in a larger configuration. The `terraform test` command can…
  - [Write Terraform Tests](https://developer.hashicorp.com/terraform/tutorials/configuration-language/test)
  - [Terraform Test](https://developer.hashicorp.com/terraform/language/tests)
  - [Terraform Module Testing](https://www.youtube.com/watch?v=1LInIWM_2UQ)

## 21. Scaling Terraform

As infrastructure grows, Terraform configurations must be structured to remain manageable, performant, and safe for teams to use concurrently. Scaling strategies include splitting state, parallelizing operations, enforcing consistent deployment workflows, and…

- **Splitting Large State**
  - Large state files slow down plans and increase the risk of conflicts. Splitting infrastructure into smaller, independently managed configurations with their own state files reduce…
- **Parallelism**
  - Terraform applies resource changes in parallel by default, up to a configurable limit controlled by the `-parallelism` flag. Increasing parallelism can speed up large deployments…
  - [Walking the graph](https://developer.hashicorp.com/terraform/internals/graph#walking-the-graph)
  - [Considerations when setting the TFE_PARALLELISM environment variable](https://support.hashicorp.com/hc/en-us/articles/10348130482451-Considerations-when-setting-the-TFE-PARALLELISM-environment-variable)
- **Deployment Workflow**
  - A consistent deployment workflow defines how infrastructure changes move from development to production. Common patterns include environment promotion, where changes are applied t…
  - [The Core Terraform Workflow](https://developer.hashicorp.com/terraform/intro/core-workflow)
  - [Terraform Basics: Core Workflow](https://www.youtube.com/watch?v=sqLD39xqcx0)
  - [Advanced Concepts and Faster Workflows in the Terraform Language](https://www.youtube.com/watch?v=J8J7ixBNF-M)
- **Version Management** `(layout)`
  - Managing Terraform and provider versions across a team requires consistent tooling. `tfenv` is a popular version manager for Terraform that allows switching between installed vers…
  - [tfenv](https://github.com/tfutils/tfenv)
  - [How to Use tfenv to Manage Multiple Terraform Versions](https://spacelift.io/blog/tfenv)
  - [Quick Tech: tfenv](https://www.youtube.com/watch?v=Smk5PrRPQsU)
- **Terragrunt**
  - Terragrunt is a thin wrapper around Terraform that adds support for keeping configurations DRY, managing dependencies between modules, and running commands across multiple modules…
  - [Terragrunt Website](https://terragrunt.gruntwork.io/)
  - [gruntwork-io/terragrunt](https://github.com/gruntwork-io/terragrunt)
  - [Terragrunt Tutorial: Examples and Use Cases](https://www.env0.com/blog/terragrunt)
- **Infracost**
  - Infracost is a cost estimation tool that integrates with Terraform to show the monthly cloud cost impact of planned infrastructure changes. It parses a Terraform plan and calculat…
  - [Infracost Website](https://www.infracost.io/)
  - [infracost/infracost](https://github.com/infracost/infracost)
  - [Shifting FinOps Left: A live demo](https://www.youtube.com/watch?v=BQeO137DDo8)

## 22. Security

Securing a Terraform workflow involves protecting secrets, enforcing policy on what infrastructure can be provisioned, and scanning configurations for misconfigurations before they reach production. A layered approach combines secret management, policy as cod…

  - [Terraform Security](https://www.terraform.io/cloud-docs/architectural-details/security-model)
  - [12 Terraform Security Best Practices](https://spacelift.io/blog/terraform-security)

- **Secret Management**
  - Secrets such as API keys, passwords, and certificates should never be stored in Terraform configuration files or committed to version control. Common approaches include injecting…
  - [Inject Secrets with Vault](https://developer.hashicorp.com/terraform/tutorials/secrets)
  - [Terraform Secrets - How to manage them](https://spacelift.io/blog/terraform-secrets)
  - [A comprehensive guide to managing secrets in your Terraform code](https://blog.gruntwork.io/a-comprehensive-guide-to-managing-secrets-in-your-terraform-code-1d586955ace1)
- **Compliance / Sentinel**
  - Sentinel is a policy as code framework built into Terraform Cloud and Enterprise. It allows teams to define rules that restrict what infrastructure can be provisioned, enforce tag…
  - [Terraform and Sentinel](https://developer.hashicorp.com/sentinel/docs/terraform)
  - [hashicorp/terraform-sentinel-policies](https://github.com/hashicorp/terraform-sentinel-policies)
  - [Enforce policy-as-code](https://www.terraform.io/use-cases/enforce-policy-as-code)
- **Terrascan**
  - Terrascan is an open-source static analysis tool that scans Terraform configurations for security and compliance violations before deployment. It checks against a library of built…
  - [Terrascan Website](https://runterrascan.io/)
  - [tenable/terrascan](https://github.com/tenable/terrascan)
  - [What is Terrascan?](https://spacelift.io/blog/what-is-terrascan)
- **Checkov** `(layout)`
  - Checkov is a static analysis tool for infrastructure as code that scans Terraform, CloudFormation, Kubernetes, and other formats for security and compliance issues. It includes hu…
  - [Checkov](https://www.checkov.io/)
  - [bridgecrewio/checkov](https://github.com/bridgecrewio/checkov)
  - [Scanning Terraform Code with Checkov](https://devopscube.com/terraform-checkov-scan/)
- **Trivy** `(layout)`
  - Trivy is a security scanner that can analyze Terraform configurations for misconfigurations in addition to scanning container images and filesystems. It checks infrastructure code…
  - [Trivy Website](https://trivy.dev/)
  - [aquasecurity/trivy](https://github.com/aquasecurity/trivy)
  - [How to secure Terraform code with Trivy](https://verifa.io/blog/how-to-secure-terraform-trivy/)
- **KICS** `(layout)`
  - KICS (Keeping Infrastructure as Code Secure) is an open-source tool from Checkmarx that scans IaC files including Terraform for security vulnerabilities, compliance issues, and mi…
  - [KICS Website](https://kics.io/index.html)
  - [checkmarx/kics](https://github.com/Checkmarx/kics)
  - [Autoremediate your Infrastructure-as-Code](https://www.youtube.com/watch?v=jVpQPTyg3hs)

## 23. HCP

HCP (HashiCorp Cloud Platform) is a managed cloud offering that hosts HashiCorp products including Terraform as a service. It provides a centralized place to manage Terraform runs, state, and policies without self-hosting the Terraform Enterprise platform.

- **What and when to use HCP?**
  - HCP Terraform is appropriate when a team wants the benefits of Terraform Cloud, such as remote runs, state management, and policy enforcement, without managing infrastructure for…
  - [Use Cases](https://developer.hashicorp.com/terraform/intro/use-cases)
- **Enterprise Features**
  - HCP Terraform Enterprise features include audit logging, single sign-on, self-hosted deployment options, Sentinel policy enforcement, team and organization management, and private…
  - [HashiCorp Cloud Platform](https://www.hashicorp.com/cloud)
  - [HCP Terraform Plans and Features](https://developer.hashicorp.com/terraform/cloud-docs/overview)
  - [How does The Infrastructure Cloud work?](https://www.youtube.com/watch?v=zWWGsJrWj5E)
- **Authentication**
  - HCP Terraform authenticates users and services through API tokens. User tokens are generated in the account settings and used for CLI access. Service account tokens are used in CI…
  - [HCP Authentication](https://developer.hashicorp.com/hcp/docs/cli/commands/auth/login)
  - [Authenticate with HCP](https://registry.terraform.io/providers/hashicorp/hcp/latest/docs/guides/auth)
  - [hashicorp/hcp-auth-login](https://github.com/hashicorp/hcp-auth-action)
- **Workspaces**
  - HCP Terraform workspaces are managed environments that store state, run history, and variable values for a specific configuration. Each workspace is linked to a version control re…
  - [Workspaces](https://developer.hashicorp.com/terraform/cloud-docs/workspaces)
  - [Organize workspaces with projects](https://developer.hashicorp.com/terraform/tutorials/cloud/projects)
  - [Organize your Terraform Cloud workspaces using Projects](https://www.youtube.com/watch?v=J1T1tbU6wAU)
- **VCS Integration**
  - HCP Terraform integrates with version control systems including GitHub, GitLab, Bitbucket, and Azure DevOps. Linking a workspace to a VCS repository triggers speculative plans on…
  - [Connecting VCS Providers to HCP Terraform](https://developer.hashicorp.com/terraform/cloud-docs/vcs)
  - [Use VCS-driven workflow](https://developer.hashicorp.com/terraform/tutorials/cloud-get-started/cloud-vcs-change)
  - [Configuring Workspace VCS Connections](https://developer.hashicorp.com/terraform/cloud-docs/workspaces/settings/vcs)
- **Run Tasks**
  - Run Tasks are integrations that execute external services at specific points in the Terraform run lifecycle, such as after a plan or before an apply. They can be used to trigger s…
  - [Run Tasks](https://developer.hashicorp.com/terraform/cloud-docs/workspaces/settings/run-tasks)
  - [Terraform Registry - Run Tasks](https://registry.terraform.io/browse/run-tasks)
  - [Run Tasks API](https://developer.hashicorp.com/terraform/cloud-docs/api-docs/run-tasks/run-tasks)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Other side boxes

- **depends_on**
  - The depends\_on meta-argument in Terraform is used to explicitly declare dependencies between resources, ensuring that one or more resources are created or destroyed only after th…

### Basic / Advanced Commands

- **-replace option in apply**
  - The `-replace` flag on `terraform apply` forces Terraform to destroy and recreate a specific resource even if no configuration changes would normally trigger replacement. It is us…
- **state pull / push**
  - `terraform state pull` downloads the current remote state and prints it to stdout. `terraform state push` uploads a local state file to the configured backend, overwriting the rem…
- **state replace-provider**
  - `terraform state replace-provider` updates all resource entries in the state that reference one provider to reference a different provider. This is used when migrating resources t…
- **state force-unlock**
  - `terraform state force-unlock` manually releases a state lock that was not properly released after an interrupted operation. It requires the lock ID, which is displayed in the err…
