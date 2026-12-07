# Linux Roadmap

**Track:** `linux`
**Type:** skill
**Source stats:** 102 content boxes, 47 content edges, 12 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Navigation Basics

In Linux, navigation between directories and files is a fundamental, yet essential function that allows you to exploit the power of the command-line interface (CLI). Mastering the basic Linux navigation commands such as `cd`, `pwd`, `ls`, and `tree` enables y…

  - [Linux for Noobs (Hands-on)](https://labex.io/courses/linux-for-noobs)
  - [Terminal Introduction: navigate the filesystem in a browser sandbox (Hands-on)](https://learn.webterm.app/en/courses/terminal-introduction)
  - [Linux Filesystem Navigation Basics](https://linuxconfig.org/filesystem-basics)
  - [Basic Navigation Commands: cd, ls, and pwd](https://www.linuxbash.sh/post/basic-navigation-commands-cd-ls-and-pwd)
  - +2 more

- **Linux Navigation Basics: Basic Commands**
  - Linux Navigation Basics is about using simple commands to move around and manage files on your computer. For example, `cd` lets you go into different folders, `ls` shows you what…
  - [Linux Filesystem Navigation Basics](https://linuxconfig.org/filesystem-basics)
  - [Linux Navigation and File Management](https://www.digitalocean.com/community/tutorials/basic-linux-navigation-and-file-management)
  - [Basic Navigation Commands: cd, ls, and pwd](https://www.linuxbash.sh/post/basic-navigation-commands-cd-ls-and-pwd)
- **Moving Files**
  - In Linux, moving files is an essential task that you will need to perform quite frequently. The `mv` command, short for move, is used to move files and directories from one locati…
  - [mv command](https://linuxhandbook.com/mv-command/)
  - [mv Cheat Sheet](https://www.commandinline.com/cheat-sheet/mv/)
  - [Linux mv Command: File Moving and Renaming](https://labex.io/tutorials/linux-linux-mv-command-file-moving-and-renaming-209743)
- **Creating Files**
  - Linux file creation uses `touch` for empty files, `echo "text" > filename` for text files, or `cat > filename` for interactive input. Commands like `mkdir` create directories. Fil…
  - [What is the Difference Between Cat and Touch Command](https://linuxways.net/centos/what-is-the-difference-between-cat-and-touch-command/)
  - [Creating and Deleting Files / Directories in Linux](https://useful.codes/creating-and-deleting-files-directories-in-linux/)
  - [Creating, Moving, and Deleting Files and Folders](https://dev.to/alkesh009/linux-basics-part-4-creating-moving-and-deleting-files-and-folders-5hip)
- **Understanding Directory Hierarchy**
  - In Linux, understanding the directory hierarchy is crucial for efficient navigation and file management. A Linux system's directory structure, also known as the Filesystem Hierarc…
  - [Linux Directory Structure Explained for Beginners](https://linuxhandbook.com/linux-directory-structure/)
  - [Overview of File System Hierarchy Standard (FHS)](https://access.redhat.com/documentation/ru-ru/red_hat_enterprise_linux/4/html/reference_guide/s1-filesystem-fhs#s3-filesystem-usr)
  - [The Linux File System Explained in 1,233 Seconds](https://youtu.be/A3G-3hp88mo?si=sTJTSzubdb0Vizjr)

## 2. Editing Files

Linux, like other operating systems, allows file editing for numerous purposes, whether you need to configure some system functionality or writing scripts. There's a variety of text editors available in Linux by default, these include: `nano`, `vi/vim`, `emac…

  - [Vim Introduction: modes, motions and operators in a browser sandbox (Hands-on)](https://learn.webterm.app/en/courses/vim-introduction)
  - [Editing Files in Linux Command Line](https://itsfoss.com/edit-files-linux/)
  - [The Complete Guide to Text Editing in Linux with Nano and Vim](https://thelinuxcode.com/how-to-edit-file-in-linux/)
  - [Vim Tutorial for Beginners](https://linuxconfig.org/vim-tutorial)

- **Vim: An Essential Tool for Editing Files** `(layout)`
  - Vim (Vi Improved) is a powerful and flexible text editor used in Unix-like systems. It builds on the original Vi editor with additional features and improvements, including multi-…
  - [Learn Vimscript The Hard Way](https://learnvimscriptthehardway.stevelosh.com/)
  - [Vim Cheat Sheet](https://vim.rtorr.com/)
  - [Learn Vim Progressively](https://yannesposito.com/Scratch/en/blog/Learn-Vim-Progressively/)
  - +2 more
- **Nano: A File Editing Tool**
  - Nano is a popular, user-friendly text editor used for creating and editing files directly within the Linux command line interface (CLI). It is an alternative to editors like `Vi`…
  - [nano - Text editor](https://www.nano-editor.org/)
  - [Editing Files With Nano in Linux](https://itsfoss.com/nano-editor-guide/)
  - [Nano in Linux](https://ioflood.com/blog/nano-linux-command/)
  - +1 more

## 3. Shell Basics

The Linux shell is a command-line interface that acts as an intermediary between users and the system kernel. Common shells include Bash, sh, and csh. Basic operations involve navigating directories, creating/deleting files, and executing commands. Shell know…

  - [Learning The Shell](https://www.linuxcommand.org/lc3_lts0010.php)
  - [What is a Shell in Linux](https://linuxsimply.com/what-is-a-shell-linux/)
  - [Learn Linux Easily](https://linuxjourney.com)

- **Command Path in Shell**
  - The command path is a variable that is used by the shell to determine where to look for the executable files to run. Linux commands are nothing but programs residing in particular…
  - [Linux path environment variable](https://linuxconfig.org/linux-path-environment-variable)
  - [How to find a path of a Linux command like a pro](https://www.cyberciti.biz/howto/finding-a-path-of-a-linux-command-like-a-pro/)
- **Environment Variables**
  - Environment variables are dynamic named values that can affect the behavior of running processes in a shell. They exist in every shell session. A shell session's environment inclu…
  - [Environment Variables in Linux](https://labex.io/tutorials/linux-environment-variables-in-linux-385274)
  - [Linux Environment Variables List, Set, Create & Remove](https://www.computernetworkingnotes.com/linux-tutorials/linux-environment-variables-list-set-create-remove.html)
  - [How to Set and List Environment Variables in Linux](https://linuxize.com/post/how-to-set-and-list-environment-variables-in-linux/)
- **Command Help**
  - Linux command help provides documentation and usage information for shell commands. Use `man command` for detailed manuals, `help command` for shell built-ins, `command --help` fo…
  - [tldr-pages/tldr](https://github.com/tldr-pages/tldr)
  - [Using the Help Command in Linux](https://linuxhandbook.com/help-command/)
  - [Chapter 10: Getting Help in Linux Terminal](https://itsfoss.com/linux-command-help/)
  - +1 more
- **Redirects**
  - Redirects change where a command's input comes from or where its output goes, instead of the default terminal screen. The `>` operator sends output to a file, overwriting it, whil…
  - [Input Output & Error Redirection in Linux](https://linuxhandbook.com/redirection-linux/)
  - [Redirections (Bash Reference Manual)](https://www.gnu.org/software/bash/manual/html_node/Redirections.html)
- **Super User**
  - The super user, commonly referred to as root, is the account with unrestricted access to every file, process, and setting on a Linux system. Regular users run commands with `sudo`…
  - [Linux Superuser Access, Explained](https://www.redhat.com/en/blog/linux-superuser-access/)
  - [Difference between the root user and super (sudo) user](https://www.computernetworkingnotes.com/linux-tutorials/difference-between-the-root-user-and-super-sudo-user.html)
  - [What is Superuser Access in Linux?](https://www.scaler.com/topics/super-user-in-linux/)

## 4. Working with Files

Working with files is an essential part of Linux and it's a skill every Linux user must have. In Linux, everything is considered a file: texts, images, systems, devices, and directories. Linux provides multiple command-line utilities to create, view, move or…

  - [Editing Files in Linux Command Line](https://itsfoss.com/edit-files-linux/)
  - [Mastering cp and mv Commands in Linux](https://dev.to/ldwit/mastering-cp-and-mv-commands-in-linux-plus-related-cmds-5cc9)
  - [Vim Tutorial for Beginners](https://linuxconfig.org/vim-tutorial)
  - [Linux Basic Files Operations](https://labex.io/tutorials/linux-basic-files-operations-270248)
  - +1 more

- **File Permissions**
  - File permissions control who can read, write, or execute a file, split into three categories: owner, group, and others. Each category can have any combination of read (r), write (…
  - [Terminal Advanced: permissions, sudo and users in a browser sandbox (Hands-on)](https://learn.webterm.app/en/courses/terminal-advanced)
  - [Linux File Permissions](https://linuxhandbook.com/linux-file-permissions/)
  - [Linux Permissions of Files](https://labex.io/tutorials/linux-permissions-of-files-270252)
  - +1 more
- **Archiving and Compressing**
  - Archiving bundles multiple files into a single file, typically using `tar`, while compressing reduces that file's size using tools like `gzip` or `bzip2`. A common pattern combine…
  - [Linux File Packaging and Compression](https://labex.io/tutorials/linux-file-packaging-and-compression-385413)
- **Copying and Renaming Files**
  - Essential Linux file operations use `cp` to copy files and `mv` to move/rename them. The `cp` command copies files from source to destination, while `mv` moves or renames files/di…
  - [mv and cp - Linux.org](https://www.linux.org/threads/mv-and-cp.54793/)
  - [Mastering cp and mv Commands in Linux](https://dev.to/ldwit/mastering-cp-and-mv-commands-in-linux-plus-related-cmds-5cc9)
  - [Linux cp Command: File Copying](https://labex.io/tutorials/linux-linux-cp-command-file-copying-209744)
  - +1 more
- **Soft and Hard Links**
  - Linux supports two types of file links. Hard links share the same inode and data as the original file - if the original is deleted, data remains accessible. Soft links (symbolic l…
  - [Hard links and Soft links in Linux Explained](https://www.redhat.com/en/blog/linking-linux-explained)
  - [Difference between hard link and soft link](https://kerneltalks.com/commands/difference-between-hard-link-and-soft-link/)
  - [How to Understand the Difference between Hard and Symbolic Links in Linux](https://labex.io/tutorials/linux-how-to-understand-the-difference-between-hard-and-symbolic-links-in-linux-409929)

## 5. Text Processing

Linux offers robust text processing capabilities essential for system administrators and developers. Users can leverage command-line tools like `awk`, `sed`, `grep`, and `cut` for tasks such as filtering, substitution, and regular expression handling. Scripti…

  - [Common Linux Text Processing Commands](https://www.commandinline.com/linux/common-linux-text-processing-commands/)
  - [Linux Filters](https://ryanstutorials.net/linuxtutorial/filters.php)
  - [Linux Text Processing Command](https://earthly.dev/blog/linux-text-processing-commands/)
  - [Master Linux Text Processing Commands](https://everythingdevops.dev/linux-text-processing-commands/)

- **Stdout, Stdin, and Stderr** `(layout)`
  - Linux processes use three standard data streams: STDIN (input), STDOUT (output), and STDERR (error messages). STDOUT handles normal command output while STDERR specifically handle…
  - [Linux Fundamentals - I/O, Standard Streams, and Redirection](https://www.putorius.net/linux-io-file-descriptors-and-redirection.html)
  - [Understanding 'stdin', 'stdout' and 'stderr' in Linux](https://www.slingacademy.com/article/understanding-stdin-stdout-and-stderr-in-linux/)
  - [Working with data streams on the Linux command line](https://opensource.com/article/18/10/linux-data-streams)
- **Cut Command** `(layout)`
  - The `cut` command is a text processing utility that allows you to cut out sections of each line from a file or output, and display it on the standard output (usually, the terminal…
  - [Cut Command in Linux | Linuxize](https://linuxize.com/post/linux-cut-command/)
  - [Linux cut Command: Text Cutting](https://labex.io/tutorials/linux-linux-cut-command-text-cutting-219187)
- **Paste** `(layout)`
  - In Linux, paste is a powerful text processing utility that is primarily used for merging lines from multiple files. It allows users to combine data by columns rather than rows, ad…
  - [Paste Command in Linux (Merge Lines)](https://linuxize.com/post/paste-command-in-linux/)
  - [7 Practical Usage of Paste Command in Linux](https://linuxhandbook.com/paste-command/)
- **Sort** `(layout)`
  - Linux provides a variety of tools for processing and manipulating text files, one of which is the sort command. The `sort` command in Linux is used to sort the contents of a text…
  - [Sort Command in Linux - 10 Useful Examples](https://linuxhandbook.com/sort-command/)
  - [Sort Command in Linux with Practical Examples](https://tecadmin.net/linux-sort-command/)
  - [Linux sort Command: Text Sorting](https://labex.io/tutorials/linux-linux-sort-command-text-sorting-219196)
- **Tr-Command** `(layout)`
  - The `tr` command in Linux is a command-line utility that translates or substitutes characters. It reads from the standard input and writes to the standard output. Although commonl…
  - [tr Command in Linux: 6 Useful Examples](https://linuxhandbook.com/tr-command/)
  - [Linux tr Command with Practical Examples](https://labex.io/tutorials/linux-linux-tr-command-with-practical-examples-422963)
- **Head Command** `(layout)`
  - The `head` command in Linux is a text processing utility that allows a user to output the first part (or the "head") of files. It is commonly used for previewing the start of a fi…
  - [Head Command in Linux - 5 Essential Examples](https://linuxhandbook.com/head-command/)
  - [Linux head Command: File Beginning Display](https://labex.io/tutorials/linux-linux-head-command-file-beginning-display-214302)
- **Tail Command** `(layout)`
  - The `tail` command in Linux is a utility used in text processing. Fundamentally, it's used to output the last part of the files. The command reads data from standard input or from…
  - [5 Practical Examples of Tail Command in Linux](https://linuxhandbook.com/tail-command/)
  - [Linux Tail Command | Linuxize](https://linuxize.com/post/linux-tail-command/)
  - [Linux tail Command: File End Display](https://labex.io/tutorials/linux-linux-tail-command-file-end-display-214303)
- **join Command** `(layout)`
  - `join` is a powerful text processing command in Linux. It lets you combine lines of two files on a common field, which works similar to the 'Join' operation in SQL. It's particula…
  - [join(1) — Linux manual page](https://www.man7.org/linux/man-pages/man1/join.1.html)
  - [join command in Linux with examples](https://linuxconfig.org/join)
  - [Linux join Command: File Joining](https://labex.io/tutorials/linux-linux-join-command-file-joining-219193)
- **Split Command** `(layout)`
  - Linux provides an extensive set of tools for manipulating text data. One of such utilities is the `split` command that is used, as the name suggests, to split large files into sma…
  - [Split Command in Linux: 9 Useful Examples](https://linuxhandbook.com/split-command/)
  - [Split Command in Linux: Usage Guide with Examples](https://ioflood.com/blog/split-linux-command/)
- **Pipe Commands** `(layout)`
  - The pipe (`|`) is a powerful feature in Linux used to connect two or more commands together. This mechanism allows output of one command to be "piped" as input to another. With re…
  - [Terminal Fundamentals: pipes, redirects and grep in a browser sandbox (Hands-on)](https://learn.webterm.app/en/courses/terminal-fundamentals)
  - [An In-Depth Guide to Pipes in Linux - TheLinuxCode](https://thelinuxcode.com/linux-pipe-command-examples/)
  - [Piping and Redirection](https://ryanstutorials.net/linuxtutorial/piping.php#piping)
  - +1 more
- **Tee** `(layout)`
  - The `tee` command reads from standard input and writes to both standard output and files simultaneously, like a T-splitter in plumbing. It enables users to view results in the ter…
  - [Tee Command in Linux Explained with Examples](https://linuxhandbook.com/tee-command/)
  - [Linux Tee Command](https://linuxize.com/post/linux-tee-command/)
- **NL (Number Lines)** `(layout)`
  - The `nl` command numbers lines in text files, providing an overview of line locations. By default, it numbers only non-empty lines, but this behavior can be modified. Syntax: `nl…
  - [nl command](https://www.computerhope.com/unix/nl.htm)
  - [Linux nl Command: Line Numbering](https://labex.io/tutorials/linux-linux-nl-command-line-numbering-210988)
  - [Master the Linux 'nl' Command: A Comprehensive Guide](https://hopeness.medium.com/master-the-linux-nl-command-a-comprehensive-guide-79c6adf50fa9)
- **WC - Text Processing** `(layout)`
  - The `wc` command is a commonly used tool in Unix or Linux that allows users to count the number of bytes, characters, words, and lines in a file or in data piped from standard inp…
  - [Wc Command in Linux (Count Number of Lines, Words, and Characters)](https://linuxize.com/post/linux-wc-command/)
  - [wc Command Examples - Linux Handbook](https://linuxhandbook.com/wc-command/)
  - [Linux wc Command: Text Counting](https://labex.io/tutorials/linux-linux-wc-command-text-counting-219200)
- **Expand** `(layout)`
  - The `expand` command converts tabs to spaces in text files, useful for consistent formatting across different systems and editors. Default conversion is 8 spaces per tab. Use `exp…
  - [expand — Linux manual page](https://www.man7.org/linux/man-pages/man1/expand.1.html)
  - [How to Use the 'expand' Command (with examples)](https://commandmasters.com/commands/expand-common/)
- **Unexpand** `(layout)`
  - The `unexpand` command converts spaces to tabs in text files, making documents more coherent and neat. Commonly used in programming scripts where tab indentation is preferred. Use…
  - [unexpand Cheat Sheet](https://www.commandinline.com/cheat-sheet/unexpand/)
  - [Master the Linux 'unexpand' Command: A Comprehensive Guide](https://hopeness.medium.com/master-the-linux-unexpand-command-a-comprehensive-guide-6966c1f90acb)
  - [Linux unexpand Command with Practical Examples](https://labex.io/tutorials/linux-linux-unexpand-command-with-practical-examples-422975)
- **Uniq** `(layout)`
  - `uniq` is an extremely useful command-line program for text processing. It aids in the examination and manipulation of text files by comparing or filtering out repeated lines that…
  - [Uniq Command in Unix and Linux: 7 Essential Examples](https://linuxhandbook.com/uniq-command/)
  - [Linux uniq Command: Duplicate Filtering](https://labex.io/tutorials/linux-linux-uniq-command-duplicate-filtering-219199)
  - [How to Use the Uniq Command to Process Lists in Linux](https://www.redhat.com/en/blog/uniq-command-lists)
- **GREP** `(layout)`
  - GREP (Global Regular Expression Print) is a powerful text search utility that finds and filters text matching specific patterns in files. It searches line by line and prints match…
  - [Ripgrep: GitHub Repository](https://github.com/BurntSushi/ripgrep)
  - [Grep and Regular Expressions for Beginners](https://ryanstutorials.net/linuxtutorial/grep.php)
  - [Linux grep Command: Pattern Searching](https://labex.io/tutorials/linux-linux-grep-command-pattern-searching-219192)
- **AWK** `(layout)`
  - AWK is a powerful text-processing language for Unix-like systems, named after its creators Aho, Weinberger, and Kernighan. It reads files line by line, identifies patterns, and ex…
  - [IBM.com: Awk by Example](https://developer.ibm.com/tutorials/l-awk1/)
  - [AWK Tutorial](https://linuxhandbook.com/awk-command-tutorial/)
  - [Linux awk Command: Text Processing](https://labex.io/tutorials/linux-linux-awk-command-text-processing-388493)
  - +1 more

## 6. Server Review

Server review in Linux involves assessing performance, security, and configuration to identify improvements and issues. Check security enhancements, log files, user accounts, network configuration, and software versions. Common commands: `free -m` for memory,…

  - [Linux Server Management Essentials](https://www.ictbroadcast.com/linux-server-management-essentials-administration-monitoring-and-maintenance-guidelines-for-success/)
  - [Essential Linux Server Maintenance Checklist](https://tecadmin.net/linux-server-maintenance-checklist/)
  - [Optimizing Linux Server Performance](https://www.linuxjournal.com/content/optimizing-linux-server-performance-benchmarking-and-advanced-techniques)

- **Uptime and Load**
  - The `uptime` command shows system running time and load averages for 1, 5, and 15-minute intervals. Load average indicates computational work and processes waiting for CPU time. H…
  - [Linux Uptime Command With Usage Examples](https://www.tecmint.com/linux-uptime-command-examples/)
  - [How to Check Uptime in Linux Command Line](https://linuxhandbook.com/uptime-command/)
  - [Linux Load Average: What is Load Average in Linux?](https://www.digitalocean.com/community/tutorials/load-average-in-linux)
- **Authentication Logs** `(layout)`
  - Authentication logs in Linux record all auth-related events like logins, password changes, and sudo commands. Located at `/var/log/auth.log` (Debian) or `/var/log/secure` (RHEL/Ce…
  - [Monitoring Linux Authentication Logs](https://betterstack.com/community/guides/logging/monitoring-linux-auth-logs/)
  - [How to Check Linux Login History - Linux Handbook](https://linuxhandbook.com/linux-login-history/)
- **Running Services** `(layout)`
  - Linux servers run various services including web, database, DNS, and mail servers. System administrators use tools like `systemctl`, `service`, `netstat`, `ss`, and `lsof` to mana…
  - [How to List Linux Services With systemctl](https://www.howtogeek.com/839285/how-to-list-linux-services-with-systemctl/)
  - [Service Management in Linux: A Comprehensive Guide](https://medium.com/@thesureshvadde/service-management-in-linux-a-comprehensive-guide-cb4c7e81dfa9)
  - [How to Manage Services in Linux: systemd and SysVinit](https://dev.to/iaadidev/how-to-manage-services-in-linux-systemd-and-sysvinit-essentials-devops-prerequisite-8-1jop)
- **Available Memory and Disk** `(layout)`
  - Linux provides tools like `free`, `vmstat`, and `top` to monitor system memory usage and performance. The `free -h` command shows total, used, free, shared, buffer/cache, and avai…
  - [5 Best Ways To Check Available Memory In Linux](https://itslinuxfoss.com/5-ways-check-available-memory-linux/)
  - [Free vs. Available Memory in Linux](https://linuxblog.io/free-vs-available-memory-in-linux/)

## 7. Process Management

Linux treats every running program as a process. Process management commands help view, control, and manipulate these processes. Key commands: `ps aux` shows running processes, `top` provides live system view, `kill -SIGTERM pid` gracefully stops processes, `…

  - [The Complete Guide to Process Management Commands](https://thelinuxcode.com/process-management-commands-linux/)
  - [Commands for Process Management in Linux](https://www.digitalocean.com/community/tutorials/process-management-in-linux)

- **Background and Foreground Processes**
  - Linux processes run in foreground (taking direct user input) or background (running independently). Send processes to background with `&` or `bg` command. Bring to foreground with…
  - [Understanding Foreground and Background Processes](https://linuxconfig.org/understanding-foreground-and-background-linux-processes)
  - [Running Linux Commands in Background and Foreground](https://linuxhandbook.com/run-process-background/)
- **Listing and Finding Processes** `(layout)`
  - Linux processes can be monitored using the `proc` virtual filesystem and commands like `ps`, `top`, and `htop`. Use `ps -ef` for process snapshots, `top`/`htop` for real-time view…
  - [The /proc File System](https://www.kernel.org/doc/html/latest/filesystems/proc.html)
  - [What is a Process in Linux/Unix?](https://www.scaler.com/topics/linux-process/)
  - [Exploring the Linux /proc Filesystem](https://www.redhat.com/en/blog/linux-proc-filesystem)
- **Process Signals** `(layout)`
  - Process signals are communication mechanisms in Linux that notify processes of synchronous or asynchronous events. Common signals include SIGINT, SIGSTOP, SIGKILL for interrupting…
  - [Understanding Linux Process Signals](https://www.ceos3c.com/linux/understanding-linux-process-signals-a-complete/)
  - [Linux Process Signals and their meaning](https://linux-audit.com/processes/linux-process-signals/)
- **Kill Processes** `(layout)`
  - The `kill` command terminates processes manually by sending specific signals to Process IDs (PIDs). Used when processes behave unexpectedly due to system bugs or accidental initia…
  - [Using Kill Command in Linux](https://linuxhandbook.com/kill-command/)
  - [Kill Command in Linux](https://linuxize.com/post/kill-command-in-linux/)
- **Process Priorities** `(layout)`
  - Linux assigns priority levels to processes for efficient resource utilization and execution timing. Priority values ("nice" values) range from -20 (highest) to +19 (lowest priorit…
  - [Understanding Process Thread Priorities in Linux](https://blogs.oracle.com/linux/post/task-priority)
  - [How To Manipulate Process Priority In Linux](https://www.itsmarttricks.com/how-to-manipulate-process-priority-in-linux-using-nice-and-renice-commands/)
- **Process Forking** `(layout)`
  - Process forking uses the `fork()` system call to create child processes from parent processes, enabling concurrent execution. Child processes are nearly perfect copies of parents…
  - [fork — Linux manual page](https://www.man7.org/linux/man-pages/man2/fork.2.html)
  - [Understanding the fork() System Call in Linux](https://thelinuxcode.com/fork-system-call-linux/)
  - [Linux Process calls: Creating process using fork](https://medium.com/@joshuaudayagiri/linux-process-calls-creating-process-using-fork-52a1eac7de8b)

## 8. User Management

Linux user management allows multiple users to interact with the system in isolation. Includes creating, deleting, modifying users and groups, assigning permissions and ownership. Key commands: `adduser`/`useradd` creates users, `deluser`/`userdel` removes us…

  - [User Account Management](https://labex.io/tutorials/linux-user-account-management-49)
  - [Creating, Modifying, and Deleting User Accounts](https://serveracademy.com/courses/linux-server-administration/creating-modifying-and-deleting-user-accounts/)
  - [User Management in Linux: A Beginner's Guide](https://dev.to/austinozor/user-management-in-linux-a-beginners-guide-to-creating-modifying-and-deleting-users-fhf)

- **Create, Update, and Delete Users** `(layout)`
  - Linux user management involves creating, updating, and deleting user accounts for system security and resource utilization. Key commands: `useradd`/`adduser` (create users), `user…
  - [Creating, Modifying, and Deleting User Accounts](https://serveracademy.com/courses/linux-server-administration/creating-modifying-and-deleting-user-accounts/)
  - [How to create, update, and delete users account on Linux](https://linuxconfig.org/how-to-create-modify-and-delete-users-account-on-linux)
  - [User Management in Linux: A Beginner's Guide](https://dev.to/austinozor/user-management-in-linux-a-beginners-guide-to-creating-modifying-and-deleting-users-fhf)
- **Users and Groups** `(layout)`
  - Linux user groups simplify system administration by managing collections of users with shared access rights to files and directories. Each user belongs to one or more groups, enab…
  - [How to create, delete, and modify groups in Linux](https://www.redhat.com/sysadmin/linux-groups)
  - [How to manage groups on Linux](https://linuxconfig.org/how-to-manage-groups-on-linux)
  - [Creating, Modifying, and Deleting User Accounts](https://serveracademy.com/courses/linux-server-administration/creating-modifying-and-deleting-user-accounts/)
  - +1 more
- **Permissions** `(layout)`
  - Linux permissions control file and directory access for users, groups, and others with read, write, and execute types. Commands include `chmod` (change permissions), `chown` (chan…
  - [Understanding Linux File Permissions](https://linuxize.com/post/understanding-linux-file-permissions/)
  - [Linux File Permissions](https://linuxhandbook.com/linux-file-permissions/)
  - [Linux Permissions of Files](https://labex.io/tutorials/linux-permissions-of-files-270252)
  - +1 more

## 9. Service Management

Service management controls Linux services (daemons) during boot and shutdown processes. Common systemctl commands include start, stop, restart, reload, status, enable/disable. Modern Linux uses systemd while older systems use SystemV or Upstart. Example: `su…

  - [How to Master Linux Service Management with Systemctl](https://labex.io/tutorials/linux-how-to-master-linux-service-management-with-systemctl-392864)
  - [Service Management in Linux: A Comprehensive Guide](https://medium.com/@thesureshvadde/service-management-in-linux-a-comprehensive-guide-cb4c7e81dfa9)
  - [How to Manage Services in Linux: systemd and SysVinit](https://dev.to/iaadidev/how-to-manage-services-in-linux-systemd-and-sysvinit-essentials-devops-prerequisite-8-1jop)

- **Creating Services**
  - Creating Linux services involves setting up background applications using systemd service files. Services run continuously performing essential tasks like web servers, databases,…
  - [How to Create a systemd Service in Linux](https://linuxhandbook.com/create-systemd-services/)
  - [A Beginner's Guide to Creating Linux Services](https://www.fosslinux.com/111815/a-guide-to-creating-linux-services-with-systemd.htm)
- **Checking Service Logs**
  - Systemd captures output from all managed services and stores it in the journal, a binary log managed by journald. You can view logs for a specific service using journalctl -u serv…
  - [Journalctl Explained: How To View And Analyze Systemd Logs.](https://uptimerobot.com/knowledge-hub/logging/journalctl-explained-how-to-view-and-analyze-systemd-logs/)
  - [How To Use journalctl to View and Manipulate systemd Logs on Linux](https://www.digitalocean.com/community/tutorials/how-to-use-journalctl-to-view-and-manipulate-systemd-logs)
- **Starting / Stopping Services**
  - Linux service management controls system services like firewall, network, and database using `systemctl` commands. Basic operations: `sudo systemctl start service_name` (start), `…
  - [Service Management in Linux: A Comprehensive Guide](https://medium.com/@thesureshvadde/service-management-in-linux-a-comprehensive-guide-cb4c7e81dfa9)
  - [How to Master Linux Service Management with Systemctl](https://labex.io/tutorials/linux-how-to-master-linux-service-management-with-systemctl-392864)
  - [How to Manage Services in Linux: systemd and SysVinit](https://dev.to/iaadidev/how-to-manage-services-in-linux-systemd-and-sysvinit-essentials-devops-prerequisite-8-1jop)
- **Checking Service Status**
  - systemctl status service-name gives a real-time snapshot of a service: whether it's active, inactive, or failed; its process ID; recent log lines; and any error messages from the…
  - [Checking the Status of a Service Without Having an Exact Name](https://www.baeldung.com/linux/initialization-managers-service-status)
- **Repositories** `(layout)`
  - Repositories are storage locations containing collections of software packages for Linux distributions. They store thousands of compiled packages specific to each distribution (.d…
  - [APT Package Manager](https://www.debian.org/doc/manuals/apt-guide/index.en.html)
  - [What is Repository in Linux?](https://linuxsimply.com/what-is-repository-in-linux/)
  - [Official Repositories - ArchWiki](https://wiki.archlinux.org/title/Official_repositories)
- **Finding and Installing Packages** `(layout)`
  - Linux package managers like `apt`, `yum`, and `dnf` automate software installation, upgrading, configuring, and removal. Debian-based systems: `sudo apt-get update && sudo apt-get…
  - [APT Package Manager](https://www.debian.org/doc/manuals/apt-guide/index.en.html)
  - [Yum Package Manager](http://yum.baseurl.org/)
  - [Using the DNF Software Package Manager](https://docs.fedoraproject.org/en-US/quick-docs/dnf/)
  - +2 more
- **Listing Installed Packages** `(layout)`
  - Linux distributions use different package managers: `apt` (Debian-based), `dnf` (Fedora), `zypper` (OpenSUSE), `pacman` (Arch). Listing installed packages helps with auditing soft…
  - [APT Package Manager](https://www.debian.org/doc/manuals/apt-guide/index.en.html)
  - [5 ways to list installed packages in Linux](https://www.howtouselinux.com/post/list-installed-packages-in-linux)
  - [Linux Package Manager Explained](https://geekflare.com/dev/linux-package-manager-explained/)

## 10. Package Management

Package management handles software installation, updates, configuration, and removal in Linux. It manages collections of files and tracks software prerequisites automatically. Common package managers include `apt` (Debian-based), `yum`/`dnf` (Red Hat-based),…

  - [APT Package Manager](https://www.debian.org/doc/manuals/apt-guide/index.en.html)
  - [Yum Package Manager](http://yum.baseurl.org/)
  - [Using the DNF Software Package Manager](https://docs.fedoraproject.org/en-US/quick-docs/dnf/)
  - [Linux Package Manager Explained](https://geekflare.com/dev/linux-package-manager-explained/)
  - +2 more

- **Snap** `(layout)`
  - Snap is a modern Linux package management system by Canonical providing self-contained packages with all dependencies included. Snaps run consistently across different Linux distr…
  - [The "snap" Command in Linux](https://linuxsimply.com/snap-command-in-linux/)
  - [How to Install and Use Snap in Various Linux Distributions](https://itsfoss.com/install-snap-linux/)
- **Install, Remove, and Upgrade Packages** `(layout)`
  - Linux package management handles installing, removing, and upgrading pre-compiled software modules. Different distributions use specific package managers: `apt` (Debian/Ubuntu), `…

## 11. Disks and Filesystems

Linux uses various filesystems to organize, store, and retrieve data from storage devices. Popular filesystems include EXT4 (robust for Linux volumes), FAT32 (compatible with all OS for removable media), NTFS, and Btrfs. Each has specific advantages and use c…

  - [Partitions And Filesystems In Linux - Introduction](https://www.linuxfordevices.com/tutorials/linux/partitions-and-filesystems)
  - [Overview of File System Hierarchy Standard (FHS)](https://access.redhat.com/documentation/ru-ru/red_hat_enterprise_linux/4/html/reference_guide/s1-filesystem-fhs#s3-filesystem-usr)
  - [Understanding Linux Filesystems: Inodes, Block Sizes, and Data](https://www.linuxjournal.com/content/understanding-linux-filesystems-inodes-block-sizes-and-data-structures)

- **Inodes** `(layout)`
  - An inode (index node) is a data structure in Linux filesystems that stores metadata about files and directories except their names and actual data. Contains file size, owner, perm…
  - [Introduction to Inodes](https://linuxjourney.com/lesson/inodes)
  - [Index Nodes — The Linux Kernel documentation](https://www.kernel.org/doc/html/latest/filesystems/ext4/inodes.html?highlight=inode)
- **Filesystems** `(layout)`
  - Filesystems define how files are stored and organized on Linux storage disks, ensuring data integrity, reliability, and efficient access. Linux supports various types like EXT4, X…
  - [Filesystems in the Linux Kernel](https://docs.kernel.org/filesystems/index.html)
  - [df command in Linux (Check Disk Space)](https://linuxize.com/post/how-to-check-disk-space-in-linux-using-the-df-command/)
  - [Partitions And Filesystems In Linux - Introduction](https://www.linuxfordevices.com/tutorials/linux/partitions-and-filesystems)
- **Mounts** `(layout)`
  - Mounting in Linux attaches filesystems to specific directories (mount points) in the directory tree, allowing the OS to access data on storage devices. The `mount` command perform…
  - [The mount command manual page](https://man7.org/linux/man-pages/man8/mount.8.html)
  - [Mounting, unmounting and the /mnt directory - The Linux Documentation Project](https://tldp.org/LDP/Linux-Filesystem-Hierarchy/html/mnt.html)
  - [Linux mount command with Examples](https://phoenixnap.com/kb/linux-mount-command)
- **LVM (Logical Volume Manager)** `(layout)`
  - LVM provides logical volume management through device mapper framework, offering flexible disk management with resizing, mirroring, and moving capabilities. Three levels: Physical…
  - [The Complete Beginner's Guide to LVM in Linux](https://linuxhandbook.com/lvm-guide/)
  - [A Beginner's Guide to LVM in Linux - It's FOSS](https://itsfoss.com/lvm-guide/)
- **Adding Disks** `(layout)`
  - Adding disks in Linux involves partitioning, creating filesystems, and mounting. Use `lsblk` to list devices, `fdisk /dev/sdX` to create partitions, `mkfs.ext4 /dev/sdX1` to creat…
  - [How to Add a New Disk](https://linuxconfig.org/how-to-add-new-disk-to-existing-linux-system)
  - [How to Add a New Disk to an Existing Linux Server](https://www.tecmint.com/add-new-disk-to-an-existing-linux/)
- **Swap Space** `(layout)`
  - Swap space extends physical memory by using disk storage when RAM is full. Inactive memory pages move to swap, freeing RAM but with performance impact due to slower disk access. S…
  - [Swap - Arch Wiki](https://wiki.archlinux.org/title/Swap)
  - [How to Increase Swap Space on Linux](https://linuxconfig.org/how-to-increase-swap-space-on-linux)

## 12. Booting Linux

Linux booting involves several stages: POST, MBR, GRUB, Kernel, Init, and GUI/CLI. The bootloader loads the kernel into memory, which detects hardware, loads drivers, mounts filesystems, starts system processes, and presents login prompts. GRUB configuration…

  - [The GNU GRUB](https://www.gnu.org/software/grub/)
  - [Booting process of Linux - Wikipedia](https://en.wikipedia.org/wiki/Booting_process_of_Linux)
  - [The Linux Booting Process](https://thelinuxcode.com/the-linux-booting-process-6-steps-described-in-detail/)

- **System Logs**
  - Linux maintains logs documenting system activities, errors, and kernel messages. Boot logs record all operations during system startup for troubleshooting. Use `dmesg` to view ker…
  - [How to Use journalctl Command to Analyze Logs in Linux](https://linuxhandbook.com/journalctl-command/)
  - [How to Check System Logs on Linux](https://www.fosslinux.com/8984/how-to-check-system-logs-on-linux-complete-usage-guide.htm)
  - [What is dmesg in Linux, And How Do I Use It?](https://linuxconfig.org/what-is-dmesg-and-how-do-i-use-it)
- **Boot Loaders**
  - Boot loaders load the OS kernel into memory when systems start. Common Linux boot loaders include GRUB (modern, feature-rich with graphical interface) and LILO (older, broader har…
  - [The GNU GRUB](https://www.gnu.org/software/grub/)
  - [Bootloader - Archlinux wiki](https://wiki.archlinux.org/title/Arch_boot_process#Boot_loader)
  - [Most Popular Linux Boot Loaders](https://thelinuxcode.com/what-is-a-boot-loader/)
  - +1 more

## 13. Networking

Linux networking enables system connections and resource sharing across platforms with robust management tools. Network configurations stored in `/etc/network/interfaces`. Key commands include `ifconfig` (deprecated) and `ip` for interface management. Support…

  - [A Comprehensive Guide to Linux Networking](https://centlinux.com/linux-networking/)
  - [A Beginner's Guide to Linux Networking Fundamentals](https://dev.to/iaadidev/a-beginners-guide-to-linux-networking-fundamentals-dev-ops-prerequisite-7-434o)
  - [Practice on Networking Fundamentals](https://linuxjourney.com/lesson/network-basics)

- **TCP/IP**
  - TCP/IP (Transmission Control Protocol/Internet Protocol) forms the backbone of internet communication, allowing computers to connect and transfer data. It comprises four layers: N…
  - [TCP/IP Commands for Linux](https://whatismyipaddress.com/tcp-ip-commands-linux)
  - [Netstat Command in Linux](https://phoenixnap.com/kb/netstat-command)
  - [Netstat Command in Linux: 13 Practical Examples](https://linuxhandbook.com/netstat-command/)
- **Subnetting**
  - Subnetting divides networks into smaller subnets to improve performance and security in Linux networking. It organizes IP addresses within IP addressing schemes, preventing confli…
  - [Understanding IP Addressing and Subnetting in Linux](https://useful.codes/understanding-ip-addressing-and-subnetting-in-linux/)
  - [The Basics of IP Subnetting | Linux Journal](https://www.linuxjournal.com/article/6287)
  - [How to Find Subnet Mask in Linux](https://www.howtouselinux.com/post/find-subnet-mask-on-linux)
- **Ethernet, ARP and RARP**
  - Three crucial Linux networking components: Ethernet enables LAN device communication, ARP (Address Resolution Protocol) translates IP addresses to MAC addresses for direct network…
  - [A Comprehensive guide to Linux Networking](https://centlinux.com/linux-networking/)
  - [A Beginner's Guide to Linux Networking Fundamentals](https://dev.to/iaadidev/a-beginners-guide-to-linux-networking-fundamentals-dev-ops-prerequisite-7-434o)
  - [ARP Explained - Address Resolution Protocol](https://www.youtube.com/watch?v=cn8Zxh9bPio)
  - +1 more
- **DHCP** `(layout)`
  - DHCP (Dynamic Host Configuration Protocol) automatically allocates IP addresses and network configuration to clients, ensuring unique addresses for each machine. In Linux, install…
  - [Dynamic Host Configuration Protocol - Wikipedia](https://en.wikipedia.org/wiki/Dynamic_Host_Configuration_Protocol)
  - [DHCP Protocol: How Dynamic Host Configuration Protocol Works](https://network-guides.com/dhcp-protocol/)
- **IP Routing**
  - IP routing in Linux involves configuring routing tables and network routes for packet forwarding across networks. The kernel handles route selection to send packets to their desti…
  - [Linux Set Up Routing with ip Command](https://www.cyberciti.biz/faq/howto-linux-configuring-default-route-with-ipcommand/)
  - [Linux Networking: A Simplified Guide to IP Addresses](https://www.linuxjournal.com/content/linux-networking-simplified-guide-ip-addresses-and-routing)
- **DNS Resolution**
  - DNS (Domain Name System) converts hostnames to IP addresses, enabling users to access websites without remembering numeric addresses. Linux systems use `/etc/resolv.conf` to confi…
  - [Setup DNS Resolution With "resolv.conf" in Examples](https://www.shellhacks.com/setup-dns-resolution-resolvconf-example/)
  - [DNS Resolution](https://wiki.archlinux.org/title/Domain_name_resolution)
  - [nslookup command](https://linuxconfig.org/nslookup-linux-command)
  - +1 more
- **SSH**
  - SSH (Secure Shell) is a cryptographic network protocol providing secure remote access, command execution, and data communication between networked computers. Replaces insecure pro…
  - [Secure Shell](https://en.wikipedia.org/wiki/Secure_Shell)
  - [Mastering SSH - A Complete Guide to Secure Shell Protocol](https://www.socketxp.com/iot/ssh-secure-shell/)
  - [What is SSH? | Secure Shell (SSH) Protocol - Cloudflare](https://www.cloudflare.com/learning/access-management/what-is-ssh/)
- **File Transfer**
  - Linux file transfer involves copying or moving files between systems over networks. Command-line tools support protocols like FTP, HTTP, SCP, SFTP, and NFS. Common commands includ…
  - [How to Use Linux FTP Command to Transfer Files](https://linuxize.com/post/how-to-use-linux-ftp-command-to-transfer-files/)
  - [Rsync Command in Linux with Examples](https://linuxize.com/post/how-to-use-rsync-for-local-and-remote-data-transfer-and-synchronization/)
  - [Using scp Command in Linux](https://linuxhandbook.com/scp-command/)
  - +1 more

## 14. Shell Programming

Shell programming (scripting) automates administrative tasks, repetitive operations, and system monitoring in Linux. Bash is the default shell and scripting language in most distributions. Scripts are text files executed by the shell, excellent for system aut…

  - [Learn Shell - Free Interactive Shell Tutorial](https://www.learnshell.org/)
  - [Bash Scripting Tutorial Series for Beginners](https://linuxhandbook.com/bash/)
  - [Linux Bash Shell Scripting Tutorial Wiki](https://bash.cyberciti.biz/guide/Main_Page)
  - [Bash Scripting on Linux - YT Playlist](https://youtube.com/playlist?list=PLT98CRl2KxKGj-VKtApD8-zCqSaN2mD4w&si=MSehStqnhSqgoMSj)

- **Literals** `(layout)`
  - Shell literals are fixed values in source code including string literals (enclosed in quotes), numeric literals (sequences of digits), and boolean literals (1=true, 0=false). Stri…
  - [Bash Tutorial - Quoting literal text](https://riptutorial.com/bash/example/2465/quoting-literal-text)
  - [Handling Special Characters in Shell Scripts](https://www.baeldung.com/linux/special-characters-in-shell-scripts)
- **Variables** `(layout)`
  - Shell variables store system or user-defined data that can change during script execution. Two categories exist: System Variables (PATH, HOME, PWD) created by Linux, and User-Defi…
  - [Learning The Shell](https://www.linuxcommand.org/lc3_lts0010.php)
  - [How to Use Variables in Bash Shell Scripts](https://linuxhandbook.com/bash-variables/)
  - [How To Read and Set Environmental and Shell Variables](https://www.digitalocean.com/community/tutorials/how-to-read-and-set-environmental-and-shell-variables-on-linux)
- **Loops** `(layout)`
  - Shell loops automate repetitive tasks with three types: `for` (iterates over lists), `while` (executes while condition true), `until` (runs until condition true). Example: `for i…
  - [Using For, While and Until Loops in Bash](https://linuxhandbook.com/bash-loops/)
  - [Bash Loops with examples](https://linuxconfig.org/bash-loops-with-examples)
- **Conditionals** `(layout)`
  - Shell conditionals allow scripts to make decisions based on conditions using `if`, `elif`, and `else` statements. These control process flow by evaluating string variables, arithm…
  - [Bash Scripting: Conditionals](https://linuxconfig.org/bash-scripting-conditionals)
  - [Using If Else in Bash Scripts \[Examples\] - Linux Handbook](https://linuxhandbook.com/if-else-bash/)
- **Debugging**
  - Shell script debugging in Linux uses tools like bash's `-x` option for execution traces, `trap`, `set` commands, and external tools like `shellcheck`. Use `#!/bin/bash -x` in scri…
  - [How To Debug a Bash Shell Script Under Linux or UNIX](https://www.cyberciti.biz/tips/debugging-shell-script.html)
  - [How to Debug a Bash Shell Script in Linux](https://www.linuxtechi.com/debugging-shell-scripts-in-linux/)
  - [How to Debug Bash Scripts](https://thelinuxcode.com/debug-bash-script/)

## 15. Troubleshooting

Linux troubleshooting involves identifying and resolving system errors, hardware/software issues, network problems, and resource management challenges. Key skills include using command-line tools, inspecting log files, understanding processes, and interpretin…

  - [Troubleshooting Linux Problems: A Beginner's Guide](https://learn.redhat.com/t5/Platform-Linux/Troubleshooting-Linux-Problems-A-Beginner-s-Guide/td-p/36236)
  - [Linux Top 20 Important Commands for Monitoring and Troubleshooting](https://medium.com/@stepstodevops/linux-top-20-important-commands-for-monitoring-and-troubleshooting-a-comprehensive-guide-for-cd5aaa37da17)
  - [10 Linux Troubleshooting Tips - dummies](https://www.dummies.com/article/technology/computers/operating-systems/linux/10-linux-troubleshooting-tips-274301/)

- **ICMP**
  - Internet Control Message Protocol (ICMP) is a supportive protocol used by network devices to communicate error messages and operational information. Essential for Linux network tr…
  - [icmp(7) — Linux manual page](https://www.man7.org/linux/man-pages/man7/icmp.7.html)
  - [Understanding ICMP Packets with Examples](https://www.howtouselinux.com/post/icmp-packets)
- **Traceroute**
  - Traceroute is a Linux network diagnostic tool that displays the path packets take from your system to a destination. It identifies routing problems, measures latency, and reveals…
  - [traceroute Command Examples in Linux](https://linuxhandbook.com/traceroute/)
  - [How to Use the traceroute Command on Linux](https://www.howtogeek.com/657780/how-to-use-the-traceroute-command-on-linux/)
- **Netstat**
  - Netstat is a command-line tool for network troubleshooting and performance measurement in Linux. It provides network statistics, open ports, routing table information, and protoco…
  - [Netstat Command in Linux](https://linuxhandbook.com/netstat-command/)
  - [How to Use netstat on Linux](https://www.howtogeek.com/513003/how-to-use-netstat-on-linux/)
- **Packet Analysis**
  - Packet analysis is a key Linux network troubleshooting skill involving capturing and analyzing network traffic to identify performance issues, connectivity problems, and security…
  - [How to Capture and Analyze Packets with tcpdump](https://www.debian.org/doc/manuals/apt-guide/index.en.html)
  - [Mastering Network Traffic Analysis in Linux](https://en.ittrip.xyz/linux/linux-network-analysis)
  - [16 Best Free and Open Source Network Analyzers](https://www.linuxlinks.com/best-free-open-source-network-analyzers/)

## 16. Containerization

Containerization is a virtualization method that encapsulates applications in containers with isolated operating environments, enabling reliable deployment across computing environments. Unlike VMs requiring full operating systems, containers share the host s…

  - [Docker](https://docker.com)
  - [Kubernetes](https://kubernetes.io)
  - [What is Containerization? - Containerization Explained - AWS](https://aws.amazon.com/what-is/containerization/)
  - [What is Containerization? - DigitalOcean](https://www.digitalocean.com/resources/articles/what-is-containerization)

- **Ping** `(layout)`
  - The `ping` command is essential for Linux network troubleshooting, checking connectivity between your host and target machines. It sends ICMP ECHO\_REQUEST packets and listens for…
  - [Ping Command in Linux](https://linuxize.com/post/linux-ping-command/)
  - [Ping Command Examples in Linux - It's FOSS](https://itsfoss.com/ping-command/)
- **Ulimits** `(layout)`
  - Ulimits (user limits) are Linux kernel features that restrict resources like file handles and memory that processes can consume. In containerization, ulimits prevent rogue process…
  - [Check and set user limits with ulimit Linux command](https://linuxconfig.org/limit-user-environment-with-ulimit-linux-command)
  - [How to Use Ulimit Command in Linux](https://linuxhandbook.com/ulimit-command/)
  - [10 Linux Troubleshooting Tips](https://www.dummies.com/article/technology/computers/operating-systems/linux/10-linux-troubleshooting-tips-274301/)
- **Cgroups** `(layout)`
  - Cgroups (control groups) are a Linux kernel feature that organizes processes into hierarchical groups and limits their resource usage (CPU, memory, disk I/O). Essential for contai…
  - [Control Groups — The Linux Kernel](https://docs.kernel.org/admin-guide/cgroup-v1/)
  - [cgroups — Linux manual page](https://www.man7.org/linux/man-pages/man7/cgroups.7.html)
  - [Introduction to Control Groups (Cgroups)](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/7/html/resource_management_guide/chap-introduction_to_control_groups)
- **Container Runtime** `(layout)`
  - Container runtime is software responsible for running containers in Linux, providing image transport, storage, execution, and network interactions. Popular options include Docker…
  - [Container Runtimes](https://kubernetes.io/docs/setup/production-environment/container-runtimes/)
  - [What are Container Runtimes? Types and Popular Runtime](https://www.wiz.io/academy/container-runtimes)
  - [What are container runtimes?](https://opensource.com/article/21/9/container-runtimes)
- **Docker**
  - Docker is an open-source containerization platform that uses OS-level virtualization to package applications with dependencies into lightweight containers. In Linux, Docker contai…
  - [Visit Dedicated Docker Roadmap](https://roadmap.sh/docker)
  - [Docker](https://docker.com)
  - [Docker Documentation](https://docs.docker.com/)
  - +1 more

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Other side boxes

- **Netfilter**
  - Netfilter is a Linux kernel framework for manipulating and filtering network packets with hooks at various stages (pre-routing, input, forward, output, post-routing). Used for fir…
