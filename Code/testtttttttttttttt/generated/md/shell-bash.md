# Shell / Bash Roadmap

**Track:** `shell-bash`
**Type:** skill
**Source stats:** 174 content boxes, 33 content edges, 14 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction

Shell, often referred to as Bash (Bourne Again Shell), is a command-line interpreter. It acts as an interface between the user and the operating system, allowing users to execute commands, run scripts, and manage files. It interprets the commands entered by t…

  - [Shell - Wikipedia](https://en.wikipedia.org/wiki/Shell_%28computing%29)
  - [The Shell Scripting Tutorial](https://www.shellscript.sh/philosophy.html)
  - [What Is a Shell ? | Learn How Shell Commands Work in the Terminal](https://www.youtube.com/watch?v=-qLrgCFynzE)
  - [Shell Scripting Tutorial for Beginners 1 - Introduction](https://www.youtube.com/watch?v=cQepf9fY6cE&list=PLS1QulWo1RIYmaxcEqw5JhK3b-6rgdWO_)

- **What is Bash?**
  - Bash, short for Bourne Again Shell, is a command-line interpreter and a shell scripting language. It's essentially a program that allows users to interact with the operating syste…
  - [Bash Guide for Beginners](https://tldp.org/LDP/Bash-Beginners-Guide/Bash-Beginners-Guide.pdf)
  - [Bash Docs](https://www.gnu.org/savannah-checkouts/gnu/bash/manual/bash.html)
  - [Bash Tutorial](https://www.w3schools.com/bash/)
  - +1 more
- **CLI vs GUI**
  - A Command Line Interface (CLI) is a text-based interface used to interact with a computer system by typing commands. A Graphical User Interface (GUI), on the other hand, utilizes…
  - [What is a CLI (Command Line Interface)?](https://aws.amazon.com/what-is/cli/)
  - [What Is a GUI?](https://www.coursera.org/articles/gui)
  - [What's the difference between a GUI and a CLI?](https://www.youtube.com/watch?v=w9u0d4C95Zs)
- **What is Scripting?**
  - Scripting is the process of writing a series of commands that are executed in a specific order by a program or scripting engine. These commands, often written in a simple, human-r…
  - [What is scripting?](https://coralogix.com/blog/what-is-scripting/)
  - [What's the difference between Programming and Scripting?](https://www.youtube.com/watch?v=7-0iBZxNq74)
  - [Bash Scripting Tutorial – Linux Shell Script and Command Line for Beginners](https://www.freecodecamp.org/news/bash-scripting-tutorial-linux-shell-script-and-command-line-for-beginners/)
  - +1 more

## 2. Popular Shells

A shell is a command-line interpreter that provides a user interface for interacting with an operating system. Different shells offer varying features, syntax, and capabilities, leading to the existence of several popular choices. These shells determine how y…

  - [8 Types of Linux Shells](https://phoenixnap.com/kb/linux-shells)
  - [What are the Different Types of Shells in Linux?](https://www.digitalocean.com/community/tutorials/different-types-of-shells-in-linux)

- **dash**
  - dash (Debian Almquist Shell) is a Unix shell that is smaller, faster, and requires fewer resources compared to Bash. It's often used as the default `/bin/sh` on Debian-based syste…
  - [Dash - Wikipedia](https://en.wikipedia.org/wiki/Almquist_shell#dash)
  - [Dash](https://wiki.archlinux.org/title/Dash)
  - [What is Dash Shell in Linux?](https://linuxhandbook.com/dash-shell/)
- **zsh**
  - Zsh, also known as the Z shell, is a Unix shell that can be used as an interactive login shell and as a shell script command interpreter. It's designed to be highly customizable a…
  - [Z Shell - Wikipedia](https://en.wikipedia.org/wiki/Z_shell)
  - [zsh - The Z shell](https://www.ibm.com/docs/en/zos/3.1.0?topic=descriptions-zsh-z-shell)
  - [Zsh: The Developer's Dream Shell! Say Goodbye to Bash! 💻✨](https://www.youtube.com/watch?v=5F4T_iTeN08)
- **cmd**
  - cmd, also known as the Command Prompt, is the default command-line interpreter on Windows operating systems. It allows users to interact with the operating system by entering text…
  - [Command Line Commands – CLI Tutorial](https://www.freecodecamp.org/news/command-line-commands-cli-tutorial/)
  - [cmd](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cmd)

## 3. Setting Up Bash

Setting up Bash involves configuring your shell environment to suit your preferences and workflow. This includes customizing the appearance of your command prompt, defining aliases for frequently used commands, setting environment variables to control program…

  - [Setting up the Bash Environment](https://letsdefend.io/blog/how-to-install-bash-on-windows)
  - [How to configure or customize Bash: My first steps for my setup](https://www.youtube.com/watch?v=wy1q5egFW6I)

- **stdin, stdout, and stderr** `(layout)`
  - In computing, standard streams are preconnected input and output communication channels between a computer program and its environment. Specifically, _stdin_ (standard input) is t…
  - [Standard Streams - Wikipedia](https://en.wikipedia.org/wiki/Standard_streams)
  - [stdin, stdout, stderr](https://www.learnlinux.org.za/courses/build/shell-scripting/ch01s04)
  - [Linux Crash Course - Data Streams (stdin, stdout & stderr)](https://www.youtube.com/watch?v=zMKacHGuIHI)

## 4. Files & Directories

Files and directories are fundamental building blocks of a file system. Files store data, such as text, images, or executable code. Directories, also known as folders, organize files and other directories in a hierarchical structure, allowing users to navigat…

- **pwd** `(layout)`
  - `pwd` (print working directory) is a command-line utility that displays the absolute path of the current directory you are working in. It essentially tells you where you are locat…
  - [How To Use pwd Command In Linux / UNIX {with examples}](https://www.cyberciti.biz/faq/pwd-linux-unix-command-examples/)
  - [Bash pwd Command - Print Working Directory](https://www.w3schools.com/bash/bash_pwd.php)
  - [How to use the pwd command: 2-Minute Linux Tips](https://www.youtube.com/watch?v=bBM_flm2Ths)
- **ls** `(layout)`
  - `ls` is a command-line utility used to list files and directories within a specified directory. By default, it displays the contents of the current working directory. It offers va…
  - [Bash ls Command - List Directory Contents](https://www.w3schools.com/bash/bash_ls.php)
  - [Learn the "ls" command! Lil' Linux Lesson!](https://www.youtube.com/watch?v=gwo--XHaz7s)
- **cd** `(layout)`
  - `cd` is a fundamental command used to change the current working directory in a shell environment. It allows you to navigate through the file system, moving from one directory to…
  - [Bash cd - Change Directory](https://www.w3schools.com/bash/bash_cd.php)
  - [There's more to learn about the "cd" command. Lil' Linux Lesson!](https://www.youtube.com/watch?v=ZRlQxx1rmng)
- **mkdir** `(layout)`
  - `mkdir` is a command-line utility used to create new directories (folders) in a file system. It allows users to organize files by grouping them into logical structures. The comman…
  - [Bash mkdir Command - Make Directories](https://www.w3schools.com/bash/bash_mkdir.php)
  - [Linux Command Line Tutorial For Beginners 6 - mkdir Command](https://www.youtube.com/watch?v=qixSaXSUs-U)
- **touch** `(layout)`
  - The `touch` command is a fundamental utility used to update the access and modification times of files and directories. If a file doesn't exist, `touch` creates an empty file with…
  - [Bash touch Command - Change File Timestamps](https://www.w3schools.com/bash/bash_touch.php)
  - [Touch Command Made Easy (Linux Crash Course)](https://www.youtube.com/watch?v=bP0dwXU8B64)
- **rm Command** `(layout)`
  - The `rm` command in Unix-like operating systems is used to remove files or directories. It permanently deletes the specified files, so caution is advised when using it. By default…
  - [Bash rm Command - Remove Files or Directories](https://www.w3schools.com/bash/bash_rm.php)
  - [Linux Command Line Tutorial For Beginners 7 - rm and rmdir commands for linux](https://www.youtube.com/watch?v=yrw6Uxs-yJk)
- **mv Command** `(layout)`
  - The `mv` command in Unix-like operating systems is used to move or rename files and directories. It allows you to relocate files from one directory to another, effectively changin…
  - [Bash mv Command - Move or Rename Files](https://www.w3schools.com/bash/bash_mv.php)
  - [Linux Commands for Beginners 06 - Moving and Renaming Files](https://www.youtube.com/watch?v=cSBYvSA9rDM)
- **cp Command** `(layout)`
  - The `cp` command in Unix-like operating systems is used to copy files and directories from one location to another. It creates an exact duplicate of the source file or directory a…
  - [Bash cp - Copy Files and Directories](https://www.w3schools.com/bash/bash_cp.php)
  - [Linux Command Line Tutorial For Beginners 8 - cp command](https://www.youtube.com/watch?v=Bnx_GAHM0wo)
- **cat** `(layout)`
  - `cat` is a command-line utility that is primarily used to display the contents of one or more files on the standard output (usually your terminal screen). It can also be used to c…
  - [Bash cat Command - Concatenate and Display Files](https://www.w3schools.com/bash/bash_cat.php)
  - [The cat Command in Linux (Featuring Real Cats) - Linux Crash Course Series](https://www.youtube.com/watch?v=z3nJlyrJYW4)
- **Find** `(layout)`
  - The `find` command is a powerful utility used to locate files and directories within a file system hierarchy. It allows you to search based on various criteria, such as name, size…
  - [10 ways to use the Linux find command](https://www.redhat.com/en/blog/linux-find-command)
  - [Linux Crash Course - The find command](https://www.youtube.com/watch?v=skTiK_6DdqU)
- **Navigate Between Directories** `(layout)`
  - Navigating between directories in a shell environment involves moving from one location in the file system to another. This is primarily achieved using the `cd` (change directory)…
  - [Terminal Basics: ., ~, / and absolute vs relative paths in a browser sandbox (Hands-on)](https://learn.webterm.app/en/courses/terminal-fundamentals)
  - [What are the differences between absolute and relative paths?](https://www.redhat.com/en/blog/linux-path-absolute-relative)
  - [Navigating the file system with Terminal](https://gomakethings.com/navigating-the-file-system-with-terminal/)
  - +2 more

## 5. Tab Completion

Tab completion is a feature in command-line interfaces that automatically completes commands, filenames, or other input based on what you've already typed. By pressing the Tab key, the shell attempts to fill in the rest of the word you're typing, saving you t…

  - [https://www.gnu.org/software/gnuastro/manual/html_node/Bash-TAB-completion-tutorial.html](https://www.gnu.org/software/gnuastro/manual/html_node/Bash-TAB-completion-tutorial.html)

*No subtopics.*

## 6. Repeat Commands

In the shell, you can easily access and reuse previously executed commands. The most common way to do this is using the up and down arrow keys to navigate through your command history. Alternatively, you can use the `history` command to view a numbered list o…

  - [How To Use Bash History Commands and Expansions on a Linux VPS](https://www.digitalocean.com/community/tutorials/how-to-use-bash-history-commands-and-expansions-on-a-linux-vps)
  - [Bash History | Your Linux Command History Explained](https://www.youtube.com/watch?v=Bth-1rLKjGU)

*No subtopics.*

## 7. Help Commands

Help commands in a shell environment provide users with information about available commands, their syntax, and options. They are essential tools for understanding how to use commands effectively and discovering new functionalities within the shell. These com…

  - [Bash man Command - User Manual](https://www.w3schools.com/bash/bash_man.php)
  - [How to get help in Bash](https://nipunarat1997.medium.com/how-to-get-help-in-bash-9b101ee7d65a)
  - [07 The Help Command Linux Shell Tutorials](https://www.youtube.com/watch?v=D4bSUqqaX3c)

*No subtopics.*

## 8. Bash Alias

A Bash alias is a shortcut or a custom name you assign to a command or a sequence of commands. Instead of typing a long command every time, you can create an alias that represents it. When you type the alias in the terminal, Bash replaces it with the original…

  - [Bash Alias](https://www.w3schools.com/bash/bash_alias.php)
  - [Linux Crash Course - Bash Aliases](https://www.youtube.com/watch?v=Ok_kD_sgNcs)

*No subtopics.*

## 9. Stop Execution

Stopping execution in a shell script refers to halting the script's progress, often due to an error, a specific condition being met, or a user's request. This can be achieved through various commands and techniques that control the flow of the script, ensurin…

  - [Bash kill Command - Terminate Processes](https://www.w3schools.com/bash/bash_kill.php)
  - [How to exit from Bash script](https://linuxconfig.org/how-to-exit-from-bash-script)
  - [Killing Processes Linux Shell Tutorial](https://www.youtube.com/watch?v=03umJo33aQg)

*No subtopics.*

## 10. Redirects & Pipelines

Redirects and pipelines are fundamental features in the shell that allow you to control the flow of data between commands. Redirects change where a command's input comes from or where its output goes, allowing you to read from files or write to files. Pipelin…

  - [Terminal Basics: pipes and redirects in a browser sandbox (Hands-on)](https://learn.webterm.app/en/courses/terminal-fundamentals)
  - [Redirections](https://www.gnu.org/software/bash/manual/html_node/Redirections.html)
  - [Unix / Linux - Shell Input/Output Redirections](https://www.tutorialspoint.com/unix/unix-io-redirections.htm)
  - [IO Redirection in Bash EXPLAINED](https://www.youtube.com/watch?v=7VaO2dxs_kg)

- **Output Redirection** `(layout)`
  - Output redirection in shell scripting allows you to control where the output of a command is sent. Instead of displaying on the terminal, you can redirect it to a file, either ove…
  - [Unix / Linux - Shell Input/Output Redirections](https://www.tutorialspoint.com/unix/unix-io-redirections.htm#:~:text=The%20output%20from%20a%20command,is%20known%20as%20output%20redirection.)
  - [Linux Question: What is /dev/null 2\>&1 ?](https://hemantjain.medium.com/linux-question-what-is-dev-null-2-1-82d75a156b5c)
  - [Linux Commands for Beginners 16 - Output Redirection](https://www.youtube.com/watch?v=NUjpOLlYv7Q)
- **Input Redirection** `(layout)`
  - Input redirection enables a command to obtain its input from a source other than the standard input (typically the keyboard). Instead of typing input directly, a command can read…
  - [Unix / Linux - Shell Input/Output Redirections](https://www.tutorialspoint.com/unix/unix-io-redirections.htm)
  - [Linux Basics: How to use Linux Standard Input and Output](https://www.youtube.com/watch?v=YYz8Y_UBrvw&t=116s)
- **Error Redirection** `(layout)`
  - Error redirection in shell scripting involves capturing and managing error messages generated by commands. By default, standard error (stderr) is displayed on the terminal. Error…
  - [Understanding stdin, stdout, stderr in Python](https://www.youtube.com/watch?v=4HY0VBBY7ok)
- **Pipes** `(layout)`
  - Pipes in shell scripting are a form of redirection that allows you to send the output of one command as the input to another command. This creates a chain of commands where the da…
  - [Pipelines](https://www.gnu.org/software/bash/manual/html_node/Pipelines.html)
  - [Bash shell basics — pipes, redirection, and coprocesses](https://paulguerin.medium.com/bash-shell-basics-pipe-and-redirection-fbb4c2c1c0ed)
  - [Bash Shell Scripting for Beginners - Using Pipes](https://www.youtube.com/watch?v=FICwAKYc0Pg)
- **Command Substitution** `(layout)`
  - Command substitution allows you to use the output of a command as an argument to another command. It essentially captures the standard output of a command and inserts it into the…
  - [Command substitution](https://www.gnu.org/software/bash/manual/html_node/Command-Substitution.html)
  - [Command substitution - Wikipedia](https://en.wikipedia.org/wiki/Command_substitution)
  - [How to use Command Substitution in Bash](https://www.youtube.com/watch?v=b8U_fz0pc-g)
- **Process Substitution** `(layout)`
  - Process substitution allows you to treat the output of a process as if it were a file. It provides a way to pass the output of one command as input to another command, without usi…
  - [Process Substitution](https://tldp.org/LDP/abs/html/process-sub.html)
  - [Handy Bash feature: Process Substitution](https://medium.com/@joewalnes/handy-bash-feature-process-substitution-8eb6dce68133)
  - [Command vs. Process substitution in Bash - explaining the difference.](https://www.youtube.com/watch?v=f3eIK5xk4vg)
  - +1 more

## 11. Text Editors

Text editors are software programs that allow users to create, open, view, and modify plain text files. They are fundamental tools for writing code, scripts, configuration files, and general text-based documents. Unlike word processors, text editors focus on…

- **Nano** `(layout)`
  - Nano is a simple, beginner-friendly text editor for Unix-like operating systems. It's designed to be easy to use, with a straightforward interface that displays command shortcuts…
  - [nano – Text editor](https://www.nano-editor.org/)
  - [How to Use Nano, the Linux Command Line Text Editor](https://linuxize.com/post/how-to-use-nano-text-editor/)
  - [How to Use Nano | Command Line Text Editor](https://www.youtube.com/watch?v=PDWHxh9HUF8)
- **Vim** `(layout)`
  - Vim is a highly configurable text editor built to enable efficient text editing. It's an improved version of the vi editor distributed with most UNIX systems. Vim is known for its…
  - [OpenVim - Interactive Vim Tutorial](https://openvim.com/)
  - [Vim Introduction: modes, motions and operators in a browser sandbox (Hands-on)](https://learn.webterm.app/en/courses/vim-introduction)
  - [Vim](https://www.vim.org/)
  - +2 more
- **Emacs** `(layout)`
  - Emacs is a highly customizable and extensible text editor, known for its powerful features and extensive ecosystem of extensions. It's more than just a text editor; it's often des…
  - [GNU Emacs](https://www.gnu.org/software/emacs/)
  - [How To Use the Emacs Editor in Linux | DigitalOcean](https://www.digitalocean.com/community/tutorials/how-to-use-the-emacs-editor-in-linux)
  - [The Absolute Beginner's Guide to Emacs](https://www.youtube.com/watch?v=48JlgiBpw_I)
- **Vi** `(layout)`
  - Vi is a powerful text editor that's been a standard part of Unix-like systems for decades. It operates in different modes, primarily command mode for issuing instructions and inse…
  - [An introduction to the vi editor](https://www.redhat.com/en/blog/introduction-vi-editor)
  - [Basics of VI editor in under 8 minutes | Vi editor Tutorial](https://www.youtube.com/watch?v=-_DvfdgR-LA)
- **Strings in Bash** `(layout)`
  - In Bash, strings are sequences of characters. They can be enclosed in single quotes (`'...'`) or double quotes (`"..."`). Single quotes treat everything literally, meaning no vari…
  - [Bash Data Types](https://www.w3schools.com/bash/bash_data_types.php)
  - [Manipulating Strings](https://tldp.org/LDP/abs/html/string-manipulation.html)
- **Numeric Data in Bash** `(layout)`
  - Bash, by default, treats all variables as strings. However, Bash can perform arithmetic operations on variables that contain numeric values. While Bash doesn't have explicit data…
  - [Arithmetic - Bash Scripting Tutorial](https://ryanstutorials.net/bash-scripting-tutorial/bash-arithmetic.php)
- **Arrays** `(layout)`
  - Arrays are ordered collections of elements, where each element can be accessed using an index. They allow you to store multiple values under a single variable name, making it easi…
  - [Bash Arrays](https://www.w3schools.com/bash/bash_arrays.php)
  - [Arrays in Pure Bash - You Suck at Programming](https://www.youtube.com/watch?v=r4Sc-DpIprk)
  - [Arrays in Bash Explained in 7 Minutes! - Indexed, Associative, and Nested / Multi-Dimensional](https://www.youtube.com/watch?v=asHJ-xfuyno)

## 12. Basic Editor Operations

Basic editor operations involve fundamental actions performed within a text editor to create, modify, and manage files. These operations include opening, saving, and closing files, as well as inserting, deleting, copying, and pasting text. Navigating through…

  - [Beginner's Guide to Nano Text Editor](https://itsfoss.com/nano-editor-guide/)
  - [GNU Emacs - Guided Tour](https://www.gnu.org/software/emacs/tour/)
  - [Linux Crash Course - nano (command-line text editor)](https://www.youtube.com/watch?v=DLeATFgGM-A)
  - [The Basics of Emacs as a Text Editor](https://www.youtube.com/watch?v=jPkIaqSh3cA)

*No subtopics.*

## 13. Bash Script Anatomy

A Bash script is essentially a plain text file containing a series of commands that the Bash interpreter executes sequentially. It typically starts with a shebang line specifying the interpreter to use, followed by comments explaining the script's purpose, an…

  - [Bash Scripting](https://linuxhandbook.com/courses/bash/)
  - [Bash Script](https://www.w3schools.com/bash/bash_script.php)
  - [Bash Scripting Tutorial for Beginners](https://www.youtube.com/watch?v=tK9Oc6AEnR4)

*No subtopics.*

## 14. Running Shell Scripts

Running a shell script involves executing a file containing a series of commands that the shell interprets and performs. This allows you to automate tasks, create reusable tools, and manage system operations by grouping commands into a single executable unit.…

  - [How to run the .sh file in Linux](https://www.hostinger.com/tutorials/how-to-run-sh-file-in-linux)
  - [How To Run the .sh File Shell Script In Linux / UNIX](https://www.cyberciti.biz/faq/run-execute-sh-shell-script/)
  - [How to run bash script in Linux | Linux in a Minute](https://www.youtube.com/watch?v=iViofyFir9o)

- **Direct Execution**
  - Direct execution involves running a shell script by specifying its path directly to the shell. This method requires the script to have execute permissions set. When you directly e…
  - [Sourcing vs Executing Script Directly](https://dillionmegida.com/p/sourcing-vs-executing-script-directly/)
  - [Source Shell Script vs Executing Shell Script - The Real Difference](https://www.youtube.com/watch?v=ZIqRmp-XBRY)
- **Running with Bash**
  - Running a shell script with Bash involves explicitly invoking the Bash interpreter to execute the commands within the script. This is typically done by using the `bash` command fo…
  - [Bash Scripting Tutorial – Linux Shell Script and Command Line for Beginners](https://www.freecodecamp.org/news/bash-scripting-tutorial-linux-shell-script-and-command-line-for-beginners/)
  - [How to run bash script in Linux | Linux in a Minute](https://www.youtube.com/watch?v=iViofyFir9o)
- **Running Shell Scripts with Source**
  - Sourcing a shell script executes the commands within the script in the _current_ shell environment, rather than in a subshell. This means that any variables, functions, or aliases…
  - [https://dillionmegida.com/p/sourcing-vs-executing-script-directly/](https://dillionmegida.com/p/sourcing-vs-executing-script-directly/)
  - [Source Shell Script vs Executing Shell Script - The Real Difference](https://www.youtube.com/watch?v=ZIqRmp-XBRY)

## 15. Bash Data Types

Bash, unlike some other programming languages, doesn't have explicit data types like integers, floats, or strings that you need to declare. Instead, everything is treated as a string. However, Bash can perform arithmetic operations on strings that contain num…

  - [Bash Data Types](https://www.w3schools.com/bash/bash_data_types.php)
  - [The Type System of Bash](https://www.celantur.com/blog/bash-type-system/)

- **Associative Arrays**
  - Associative arrays, also known as dictionaries or hash maps in other programming languages, are data structures that store key-value pairs. Unlike regular arrays which use numeric…
  - [Associative arrays in Bash](https://rednafi.com/misc/associative-arrays-in-bash/)
  - [Creating And Using An Associative Array In A Bash Script | by Linux Root Room](https://medium.com/@linuxrootroom/create-and-use-associative-array-in-bash-script-5f4e32a00577)
  - [Arrays in Bash Explained in 7 Minutes! - Indexed, Associative, and Nested / Multi-Dimensional](https://www.youtube.com/watch?v=asHJ-xfuyno)

## 16. Comments

Comments are explanatory notes added to code to make it easier to understand. They are ignored by the interpreter or compiler, meaning they don't affect how the program runs. They are primarily for human readers to understand the purpose and logic behind the…

  - [Writing Comments in Bash Scripts](https://linuxize.com/post/bash-comments/)
  - [How to Comment in Bash](https://phoenixnap.com/kb/bash-comment)
  - [Comments - Bash Scripting](https://www.youtube.com/watch?v=Ky9AiwIeORA)

- **Positional Parameters** `(layout)`
  - Positional parameters in shell scripting are variables that hold the command-line arguments passed to a script. These parameters are represented by special variables like `$1`, `$…
  - [Bash Positional Parameters](https://adminschoice.com/bash-positional-parameters/)
  - [Positional Parameters](https://www.gnu.org/software/bash/manual/html_node/Positional-Parameters.html)
- **$0 in Shell Scripting** `(layout)`
  - In shell scripting, `$0` is a special variable that holds the name of the script being executed. It essentially represents the command used to invoke the script. This can be the s…
  - [Understanding Special Parameters in Linux Shell Scripting](https://medium.com/@tradingcontentdrive/understanding-special-parameters-in-linux-shell-scripting-0-62768f49fb34)
  - [Using BASH Script Arguments](https://www.youtube.com/watch?v=vsRBWCfMf9A)
- **Script Arguments using $@** `(layout)`
  - `$@` is a special variable in shell scripting that expands to all the positional parameters (arguments) passed to a script. Each argument is treated as a separate word, even if it…
  - [Understanding Special Parameters in Linux Shell Scripting:](https://medium.com/@tradingcontentdrive/understanding-special-parameters-in-linux-shell-scripting-0-62768f49fb34)
- **$*** `(layout)`
  - `$*` is a special variable in shell scripting that expands to all the positional parameters (arguments) passed to a script or function. It represents all the arguments as a single…
  - [Understanding Special Parameters in Linux Shell Scripting](https://medium.com/@tradingcontentdrive/understanding-special-parameters-in-linux-shell-scripting-0-62768f49fb34)
- **Number of Script Arguments ($#)** `(layout)`
  - `$#` is a special variable in shell scripting that represents the number of arguments passed to a script when it is executed. It's a simple integer value that allows you to determ…
  - [Understanding Special Parameters in Linux Shell Scripting](https://medium.com/@tradingcontentdrive/understanding-special-parameters-in-linux-shell-scripting-0-62768f49fb34)
- **Shift** `(layout)`
  - The `shift` command in shell scripting renames the command-line arguments. Specifically, it moves each argument one position to the left. The value of `$2` becomes `$1`, the value…
  - [BASH Shifting Argument Variables Linux Shell Tutorial](https://www.youtube.com/watch?v=fJSUVGlQ1E8)

## 17. Bash Operators

Bash operators are special symbols or characters that perform specific actions or comparisons within a Bash script or command line. They are fundamental building blocks for controlling program flow, manipulating data, and performing various operations like ar…

  - [Bash Operators](https://www.w3schools.com/bash/bash_operators.php)
  - [Operators](https://tldp.org/LDP/abs/html/ops.html)

- **Variables Best Practices** `(layout)`
  - Using variables effectively in shell scripts involves following certain guidelines to improve readability, maintainability, and prevent errors. This includes choosing descriptive…
  - [Guide to Naming Conventions for Shell Variables](https://www.baeldung.com/linux/shell-variable-naming-conventions)
  - [Shell Script Best Practices](https://sharats.me/posts/shell-script-best-practices/)
- **Arithmetic Operators in Bash**
  - Arithmetic operators in Bash are symbols used to perform mathematical calculations within shell scripts. These operators allow you to add, subtract, multiply, divide, and find the…
  - [Bash Math Operations (Bash Arithmetic) Explained](https://phoenixnap.com/kb/bash-math)
  - [Bash Operators](https://www.w3schools.com/bash/bash_operators.php)
  - [Arithmetic Expressions - Bash Programming Tutorial](https://www.youtube.com/watch?v=rjuB3X8MOQc)
- **Comparison Operators in Bash** `(layout)`
  - Comparison operators in Bash are used to compare values, typically numbers or strings. These operators allow you to create conditional statements within your scripts, enabling dif…
  - [Other Comparison Operators](https://tldp.org/LDP/abs/html/comparison-ops.html)
  - [Bash Operators](https://www.w3schools.com/bash/bash_operators.php)
  - [Shell Scripting: Comparison Operators and If Statements](https://medium.com/@kadimasam/shell-scripting-comparison-operators-and-if-statements-9e0277fd60b8)
  - +1 more
- **String Operators** `(layout)`
  - String operators in Bash are symbols or keywords used to perform operations on strings, such as checking if a string is empty, comparing strings, extracting substrings, or determi…
  - [Bash String Comparison: The Comprehensive Guide](https://www.namehero.com/blog/bash-string-comparison-the-comprehensive-guide/)
  - [String Operators](https://www.oreilly.com/library/view/learning-the-bash/1565923472/ch04s03.html)
- **Logical Operators in Bash** `(layout)`
  - Logical operators in Bash are used to combine or modify conditional expressions. They allow you to create more complex tests within your scripts, enabling you to execute commands…
  - [How to program with Bash: Logical operators and shell expansions](https://opensource.com/article/19/10/programming-bash-logical-operators-shell-expansions)
  - [Logical Operators - Bash Programming Tutorial 8](https://www.youtube.com/watch?v=sDRHmbRlNT8)
- **File Test Operators** `(layout)`
  - File test operators in Bash are used to check the type and attributes of files. These operators allow you to determine if a file exists, if it's a regular file or a directory, if…
  - [File test operators](https://tldp.org/LDP/abs/html/fto.html)
  - [Bash Tests](https://docs.rockylinux.org/10/books/learning_bash/05-tests/)
  - [Shell Scripting Tutorial for Beginners 6 - File test operators](https://www.youtube.com/watch?v=uVi5o38NGi0)

## 18. Input/Output

Input/Output (I/O) refers to the communication between a computer program and the outside world. This involves receiving data (input) from sources like the keyboard, files, or other programs, and sending data (output) to destinations such as the terminal, fil…

- **Read User Input** `(layout)`
  - Reading user input in a shell script allows the script to interact with the person running it. This is achieved by pausing the script's execution and waiting for the user to type…
  - [User Input!](https://ryanstutorials.net/bash-scripting-tutorial/bash-input.php)
  - [Reading User Input](https://www.warp.dev/terminus/bash-reading-user-input)
  - [How do I read user input into a variable in Bash | Shell Scripting Tutorial for Beginners](https://www.youtube.com/watch?v=Sc2v6Dj3Z4M)
- **printf Formatting** `(layout)`
  - `printf` is a command-line utility used to format and print text in a specific way. It allows you to control the appearance of output by using format specifiers, which define how…
  - [Bash printf Command](https://linuxize.com/post/bash-printf-command/)
  - [Bash printf](https://www.warp.dev/terminus/bash-printf)
  - [Bash: printf usage and example](https://www.youtube.com/watch?v=_mi0O52_gwU)
- **Here Documents** `(layout)`
  - Here documents (or "heredocs") are a way to redirect multiple lines of input to a command. Instead of typing input directly into the terminal or reading from a file, you can embed…
  - [Here documents](https://tldp.org/LDP/abs/html/here-docs.html)
  - [Heredoc: A Deep Dive](https://medium.com/@oduwoledare/heredoc-a-deep-dive-23c82992e522)
  - [Heredocs in Bash! Understanding how they work and a few gotchas. You Suck at Programming](https://www.youtube.com/watch?v=-a1VAole01s)
- **Here Strings**
  - Here strings provide a way to pass strings to commands as standard input. They are a simplified form of here documents, designed for single-line input. Instead of redirecting a fi…
  - [Here Strings](https://tldp.org/LDP/abs/html/x17837.html)
  - [Here Strings in Bash! Redirecting a string into stdin. You Suck at Programming](https://www.youtube.com/watch?v=0cWuZvw8lXc)
- **Arithmetic Expansion** `(layout)`
  - Arithmetic expansion allows you to perform mathematical calculations directly within your shell scripts. It uses the `$((...))` syntax to evaluate expressions, treating the conten…
  - [Arithmetic Expansion (Bash Reference Manual)](https://www.gnu.org/software/bash/manual/html_node/Arithmetic-Expansion.html)
  - [Bash Math Operations (Bash Arithmetic) Explained {+11 Examples}](https://phoenixnap.com/kb/bash-math)
  - [Arithmetic Expressions - Bash Programming Tutorial 4](https://www.youtube.com/watch?v=rjuB3X8MOQc)

## 19. Script Arguments

Script arguments are values passed to a shell script when it is executed. These arguments allow you to customize the script's behavior without modifying the script's code directly. They are accessed within the script using positional parameters like `$1`, `$2…

  - [Using Arguments in Bash Scripts](https://refine.dev/blog/bash-script-arguments/#introduction)
  - [Adding arguments and options to your Bash scripts](https://www.redhat.com/en/blog/arguments-options-bash-scripts)
  - [Passing Arguments to the Script | Shell Scripting Tutorial for Beginners](https://www.youtube.com/watch?v=Gexu9M7p5aU)

*No subtopics.*

## 20. Exit Codes

Exit codes are numerical values returned by a program or script upon completion. These codes signal whether the execution was successful or if any errors occurred. By convention, an exit code of 0 typically indicates success, while any non-zero value signifie…

  - [Linux bash exit status and how to set exit status in bash](https://www.cyberciti.biz/faq/linux-bash-exit-status-set-exit-statusin-bash/)

- **Exit Codes and $?** `(layout)`
  - Exit codes are numerical values returned by a program or script upon completion, signaling whether it executed successfully or encountered an error. The special variable `$?` in B…
  - [$? - Linux Bash Shell Scripting Tutorial Wiki](https://bash.cyberciti.biz/guide/$%3F)
- **Exit Codes** `(layout)`
  - Exit codes are numerical values returned by a program or script upon completion. These codes signal whether the execution was successful or if any errors occurred. By convention,…
- **Exit Codes: Success vs. Failure** `(layout)`
  - Exit codes are numerical values returned by a program or script upon completion, signaling whether it executed successfully or encountered an error. A zero (0) exit code typically…
- **For Loops** `(layout)`
  - A "for" loop is a control flow statement that allows you to repeatedly execute a block of code a specific number of times or for each item in a list. It's a fundamental programmin…
  - [Bash Loops](https://www.w3schools.com/bash/bash_loops.php)
  - [Bash For Loop Examples](https://www.cyberciti.biz/faq/bash-for-loop/)
  - [What are Loops in Bash? \[18 of 20\] | Bash for Beginners](https://www.youtube.com/watch?v=aEm96vacnkw)
- **While Loops** `(layout)`
  - A `while` loop in shell scripting repeatedly executes a block of code as long as a specified condition remains true. It's a fundamental control flow statement that allows you to a…
  - [Bash While Loop Examples](https://www.cyberciti.biz/faq/bash-while-loop/)
  - [Bash Loops](https://www.w3schools.com/bash/bash_loops.php)
  - [How To Write Bash Scripts In Linux - Complete Guide (Part 7 - While Loops)](https://www.youtube.com/watch?v=R0tTsdQ_9Vw)
- **Until Loops** `(layout)`
  - An `until` loop in shell scripting repeatedly executes a block of code as long as a specified condition is false. The loop continues to iterate until the condition becomes true, a…
  - [Bash Until Loop](https://linuxize.com/post/bash-until-loop/)
  - [Bash until Loop](https://www.youtube.com/watch?v=8x2EfVSGwQc)

## 21. String Manipulation

String manipulation involves modifying or extracting parts of text data. This can include tasks like finding specific characters, replacing substrings, changing the case of letters, or extracting portions of a string based on delimiters or patterns. These ope…

  - [Manipulating Strings](https://tldp.org/LDP/abs/html/string-manipulation.html)

- **String Length**
  - Determining the length of a string is a common task in scripting. It involves finding the number of characters present in a given string, which can be useful for validation, forma…
  - [How to Find Length of String in Bash \[Quick Tip\]](https://linuxhandbook.com/bash-string-length/)
  - [Bash String Manipulation Examples – Length, Substring, Find and Replace](https://www.thegeekstuff.com/2010/07/bash-string-manipulation/)
  - [Counting Characters in a Bash String - Quick Tip](https://www.youtube.com/watch?v=mK7hutk2yCE)
- **Substring Extraction** `(layout)`
  - Substring extraction involves selecting a portion of a string based on its position within the string. This is done by specifying the starting point and the length of the desired…
  - [Extracting a Substring in Bash](https://www.baeldung.com/linux/bash-substring)
  - [How to Extract Bash Substring](https://kodekloud.com/blog/bash-substring/)
  - [Creating substrings in Bash - Basic String Manipulation - You Suck at Programming #045](https://www.youtube.com/watch?v=KPVm06L55gc)
- **Pattern Replacement** `(layout)`
  - Pattern replacement in shell scripting involves finding specific patterns within strings and substituting them with other strings. This is a fundamental text processing technique…
  - [Parameter Substitution](https://tldp.org/LDP/abs/html/parameter-substitution.html)
  - [How to Use Bash String Substitution Effectively](https://labex.io/tutorials/shell-how-to-use-bash-string-substitution-effectively-398333)
  - [sed: Easily replace strings across files | #7 Practical Bash](https://www.youtube.com/watch?v=91msRzo0VYw)
- **Case Conversion** `(layout)`
  - Case conversion involves changing the case of characters within a string. This typically means converting lowercase letters to uppercase, uppercase letters to lowercase, or applyi…
  - [Bash Shell Convert Uppercase to Lowercase in Linux](https://www.cyberciti.biz/faq/linux-unix-shell-programming-converting-lowercase-uppercase/)
  - [How to Transform Text Case in Bash](https://labex.io/tutorials/shell-how-to-transform-text-case-in-bash-391560)
  - [Bash Shell Scripting For Beginners - Case Statement](https://www.youtube.com/watch?v=DA-Ilf15_r8)
- **Function Scopes** `(layout)`
  - Function scope determines the visibility and accessibility of variables within a function. In shell scripting, variables can have either global or local scope. Global variables ar…
  - [Bash Functions](https://linuxize.com/post/bash-functions/)
  - [Bash Functions – Declaration, Scope, Arguments, etc](https://www.webservertalk.com/bash-functions/)
  - [Crash-Course! Functions in Bash quickly explained and demystified!](https://www.youtube.com/watch?v=0tycTrpbWKs)

## 22. File Permissions

File permissions in Unix-like operating systems, such as Linux and macOS, control who can access and modify files and directories. These permissions are typically represented by three categories: owner, group, and others. Each category can have read, write, a…

  - [File permissions](https://linuxcommand.org/lc3_lts0090.php)
  - [Linux File Permissions in 5 Minutes | MUST Know!](https://www.youtube.com/watch?v=LnKoncbQBsM)

- **rwx File Permissions** `(layout)`
  - In Unix-like operating systems, file permissions control who can access and modify files and directories. The "rwx" notation represents the three fundamental permission types: "r"…
  - [Permissions](https://linuxcommand.org/lc3_lts0090.php)
  - [Linux Crash Course - Understanding File Permissions](https://www.youtube.com/watch?v=4N4Q576i3zA)
- **chmod** `(layout)`
  - `chmod` is a command-line utility used to change the access permissions of files or directories. These permissions determine who can read, write, or execute a file. It allows you…
  - [Permissions](https://linuxcommand.org/lc3_lts0090.php)
  - [Linux Crash Course - Understanding File Permissions](https://www.youtube.com/watch?v=4N4Q576i3zA)
- **chown** `(layout)`
  - `chown` is a command-line utility used to change the ownership of files or directories. It allows you to modify the user and/or group associated with a file, effectively controlli…
  - [Permissions](https://linuxcommand.org/lc3_lts0090.php)
  - [Linux Crash Course - Understanding File Permissions](https://www.youtube.com/watch?v=4N4Q576i3zA)
- **chgrp** `(layout)`
  - `chgrp` is a command-line utility used to change the group ownership of a file or directory. It allows you to specify a new group that should be associated with the file, controll…
  - [Permissions](https://linuxcommand.org/lc3_lts0090.php)
  - [Linux Crash Course - Understanding File Permissions](https://www.youtube.com/watch?v=4N4Q576i3zA)

## 23. Conditionals

Conditionals in shell scripting allow you to execute different blocks of code based on whether a certain condition is true or false. This enables your scripts to make decisions and respond dynamically to different situations, making them more versatile and po…

  - [Bash Conditional Expressions (Bash Reference Manual)](https://www.gnu.org/software/bash/manual/html_node/Bash-Conditional-Expressions.html)
  - [Bash If...Else](https://www.w3schools.com/bash/bash_conditions.php)
  - [How To Write Bash Scripts In Linux - Complete Guide (Part 5 - If Statements)](https://www.youtube.com/watch?v=YrE1Qg-Aw0Q)

- **Conditionals - if** `(layout)`
  - The `if` statement in shell scripting allows you to execute different blocks of code based on whether a certain condition is true or false. It's a fundamental control flow mechani…
  - [Bash If...Else](https://www.w3schools.com/bash/bash_conditions.php)
  - [How To Write Bash Scripts In Linux - Complete Guide (Part 5 - If Statements)](https://www.youtube.com/watch?v=YrE1Qg-Aw0Q)
- **Case Statements** `(layout)`
  - Case statements provide a way to execute different blocks of code based on the value of a variable or expression. They offer a structured alternative to multiple `if-elif-else` st…
  - [Case statements](https://linuxize.com/post/bash-case-statement/)
  - [Using case statements](https://tldp.org/LDP/Bash-Beginners-Guide/html/sect_07_03.html)
  - [Bash Shell Scripting For Beginners - Case Statement](https://www.youtube.com/watch?v=DA-Ilf15_r8)

## 24. Loops

Loops are programming constructs that allow you to repeatedly execute a block of code. They automate repetitive tasks by iterating over a sequence of values or until a certain condition is met. This avoids writing the same code multiple times and makes script…

  - [Bash Loops](https://www.w3schools.com/bash/bash_loops.php)

- **Break and Continue in Loops**
  - `break` and `continue` are control flow statements used within loops to alter their execution. The `break` statement immediately terminates the loop, transferring control to the n…
  - [Bash Loops](https://www.w3schools.com/bash/bash_loops.php)
  - [Bash break and continue](https://linuxize.com/post/bash-break-continue/)
  - [Break and continue](https://tldp.org/LDP/Bash-Beginners-Guide/html/sect_09_05.html)
  - +1 more
- **set -x** `(layout)`
  - `set -x` is a debugging tool used in shell scripts to trace the execution of commands. When enabled, the shell will print each command to standard error (stderr) before it is exec…
  - [Mastering Selective Debugging in Bash/Shell Scripts with set -x and set +x](https://medium.com/@maheshwar.ramkrushna/mastering-selective-debugging-in-bash-shell-scripts-with-set-x-and-set-x-ef6b7e83fb37)
  - [Difference between bash -x and set -x](https://how.dev/answers/bash--x-and-set--x)
  - [Using set -x and set -e in Shell Scripting: A Guide for Enhanced Debugging and Error Handling](https://www.hackerone.com/blog/using-set-x-and-set-e-shell-scripting-guide-enhanced-debugging-and-error-handling)
  - +1 more
- **Bash -n** `(layout)`
  - The `bash -n` option is a debugging tool that allows you to perform a syntax check on your Bash script without actually executing it. This is useful for identifying errors like ty…
  - [The Set Builtin (-n option)](https://www.gnu.org/software/bash/manual/html_node/The-Set-Builtin.html)
- **Shellcheck** `(layout)`
  - Shellcheck is a static analysis tool for shell scripts. It helps identify and fix common syntax errors, semantic issues, and stylistic problems in your Bash/Shell scripts before y…
  - [Shellcheck](https://www.shellcheck.net/)
  - [Shellcheck](https://github.com/koalaman/shellcheck)
  - [How to Improve and Debug Your Shell Scripts with ShellCheck](https://linuxconfig.org/how-to-improve-and-debug-your-shell-scripts-with-shellcheck)
  - +1 more

## 25. Functions

Functions in shell scripting are reusable blocks of code that perform a specific task. They allow you to organize your scripts, avoid repetition, and make your code more readable and maintainable. You can define a function, give it a name, and then call it mu…

  - [Bash Functions](https://www.w3schools.com/bash/bash_functions.php)
  - [Crash-Course! Functions in Bash quickly explained and demystified!](https://www.youtube.com/watch?v=0tycTrpbWKs)

- **Recursive Functions**
  - Recursive functions are functions that call themselves within their own definition. This allows a function to repeat a process until a specific condition is met, breaking down a c…
  - [Recursive function](https://bash.cyberciti.biz/guide/Recursive_function)
  - [How to implement a recursive function in a Bash script?](https://labex.io/questions/how-to-implement-a-recursive-function-in-a-bash-script-18293)
  - [What is Recursion in bash (Bash 23)](https://www.youtube.com/watch?v=K_BgGxtK2gE)

## 26. Debugging

Debugging is the process of identifying and removing errors or defects from software code. It involves systematically testing, analyzing, and correcting issues that cause a program to behave unexpectedly or produce incorrect results. Effective debugging relie…

  - [Debugging Bash scripts](https://tldp.org/LDP/Bash-Beginners-Guide/html/sect_02_03.html)

- **Bash Debug**
  - The Bash Debug extension for VS Code, powered by `bashdb`, allows you to debug Bash scripts directly within the VS Code editor. It provides features like breakpoints, stepping thr…
  - [vscode-bash-debug](https://github.com/rogalmic/vscode-bash-debug)
  - [Bash Debug](https://marketplace.visualstudio.com/items?itemName=rogalmic.bash-debug)

## 27. Error Handling

Error handling in shell scripting refers to the methods and techniques used to detect, manage, and respond to errors that occur during the execution of a script. It involves checking the exit status of commands, using conditional statements to handle differen…

  - [Error handling in Bash scripts](https://www.redhat.com/en/blog/error-handling-bash-scripting)
  - [Writing Bash Scripts Like A Pro - Part 2 - Error Handling](https://dev.to/unfor19/writing-bash-scripts-like-a-pro-part-2-error-handling-46ff)
  - [Shell Script Error Handling: Master Bash Scripting for Robust Code](https://www.youtube.com/watch?v=uFJiDD1B5I4)

- **set -e** `(layout)`
  - `set -e` is a shell command that instructs the shell to exit immediately if a command exits with a non-zero status. This is a way to ensure that your script stops executing as soo…
  - [Executing Code after an Error Occurs with Bash When Using set e](https://nickjanetakis.com/blog/executing-code-after-an-error-occurs-with-bash-when-using-set-e)
  - [Allowing for Errors in Bash When You Have set -e Defined](https://nickjanetakis.com/blog/allowing-for-errors-in-bash-when-you-have-set-e-defined)
  - [Shell Script Error Handling: Master Bash Scripting for Robust Code](https://www.youtube.com/watch?v=uFJiDD1B5I4)
- **set -o** `(layout)`
  - The `set -o` command in shell scripting is used to modify shell options, which control the behavior of the shell. These options can affect how the shell interprets commands, handl…
  - [Prevent Unset Variables in Your Shell / Bash Scripts with set nounset](https://nickjanetakis.com/blog/prevent-unset-variables-in-your-shell-bash-scripts-with-set-nounset)
  - [set -e, -u, -o, -x pipefail explanation](https://gist.github.com/mohanpedala/1e2ff5661761d3abd0385e8223e16425)
  - [Prevent Unset Variables in Your Shell / Bash Scripts with set -o nounset](https://www.youtube.com/watch?v=Kly_6DhfHwE)
- **set -u** `(layout)`
  - The `set -u` command in shell scripting treats unset variables as an error. When this option is enabled, the script will exit immediately if it tries to use a variable that has no…
  - [set -e, -u, -o, -x pipefail explanation](https://gist.github.com/mohanpedala/1e2ff5661761d3abd0385e8223e16425)
- **Trap** `(layout)`
  - `trap` is a shell command used to specify actions to be taken upon receiving signals. Signals are notifications sent to a process to indicate an event, such as termination, interr…
  - [Bash trap Command Explained](https://phoenixnap.com/kb/bash-trap-command)
  - [The Bash Trap Command](https://www.linuxjournal.com/content/bash-trap-command)
  - [Trapping signals with trap in Bash! Responding to Unix signals. You Suck at Programming #064](https://www.youtube.com/watch?v=aXovP1sUtoE)
- **Error Logging** `(layout)`
  - Error logging is the process of recording errors that occur during the execution of a script or program. This involves capturing information about the error, such as the type of e…
  - [Bash Logging and Error Reporting Exercises, Solutions & Explanation](https://www.w3resource.com/bash-script-exercises/logging-and-error-reporting.php)
  - [Standard Error and Logging in Shell Scripts](https://codesignal.com/learn/courses/bash-script-error-handling/lessons/standard-error-and-logging-in-shell-scripts)

## 28. Regular Expressions

Regular expressions (regex) are sequences of characters that define a search pattern. They are used to match, locate, and manipulate text based on specific patterns. Regex provides a powerful way to search for strings that match a certain format, such as emai…

  - [Regular expressions](https://tldp.org/LDP/Bash-Beginners-Guide/html/sect_04_01.html)
  - [Bash Regex: How to Use Regex in a Shell Script](https://kodekloud.com/blog/regex-shell-script/)
  - [Beginners Guide to Bash Regex (With Code Examples)](https://zerotomastery.io/blog/bash-regex/)

- **Basic Regex Syntax**
  - Regular expressions (regex) are sequences of characters that define a search pattern. They are used to match, locate, and manipulate text based on patterns. Basic regex syntax inv…
  - [Regular expressions](https://tldp.org/LDP/Bash-Beginners-Guide/html/sect_04_01.html)
  - [Regular expressions](https://computing.stat.berkeley.edu/tutorial-using-bash/regex.html)
  - [Bash Regex Tutorial for Beginners (regular expressions)](https://www.fullstackfoundations.com/blog/bash-regex)
  - +1 more
- **Extended Regular Expressions**
  - Extended regular expressions (EREs) are a more powerful and flexible version of basic regular expressions. They offer additional metacharacters and features that simplify pattern…
  - [Extended Regular Expressions](https://pressbooks.senecapolytechnic.ca/uli101/chapter/extended-regular-expressions/)

## 29. Process Management

Process management involves controlling and monitoring the execution of programs within an operating system. It includes tasks such as creating new processes, scheduling their execution, allocating resources, and handling inter-process communication. Effectiv…

  - [Managing processes](https://computing.stat.berkeley.edu/tutorial-using-bash/managing-processes.html)
  - [ProcessManagement - Greg's Wiki Greg's](https://mywiki.wooledge.org/ProcessManagement)
  - [Bash Process Management: How to Tame Your Shell Like a Pro](https://itldc.com/en/blog/bash-process-management-how-to-tame-your-shell-like-a-pro/)
  - [#4 - Bash command for Process Management](https://www.youtube.com/watch?v=O4C6_TJ-iws)

- **Jobs** `(layout)`
  - In a shell environment, a job represents a process or a group of processes that are running in the background or foreground. The `jobs` command provides a way to list the currentl…
  - [Job Control Basics](https://www.gnu.org/software/bash/manual/html_node/Job-Control-Basics.html)
  - [Jobs and Job Control in Bash Shell](https://www.baeldung.com/linux/jobs-job-control-bash)
  - [099 Bash Jobs & Signals - Bringing Jobs Back To The Command Line](https://www.youtube.com/watch?v=xu2lGV-kISI)
- **nohup** `(layout)`
  - `nohup` is a command-line utility used to run a command immune to hangups, with output redirected to a file. This allows a process to continue running in the background even after…
  - [How to use the nohup command in Linux](https://www.hostinger.com/tutorials/nohup-command-in-linux)
  - [How to Use the nohup Command in Linux](https://www.digitalocean.com/community/tutorials/nohup-command-in-linux)
  - [Nohup - Hangup Immune Commands - Commands for Linux](https://www.youtube.com/watch?v=rTB-HuuszLs)
  - +1 more
- **fg and bg** `(layout)`
  - `fg` and `bg` are shell commands used to manage processes. `bg` moves a process to the background, allowing you to continue using the terminal while the process runs. `fg` brings…
  - [Linux Commands: jobs, bg, and fg](https://www.redhat.com/en/blog/jobs-bg-fg)
  - [Job Control Commands](https://tldp.org/LDP/abs/html/x9644.html)
  - [How To Use Bash's Job Control to Manage Foreground and Background Processes](https://www.digitalocean.com/community/tutorials/how-to-use-bash-s-job-control-to-manage-foreground-and-background-processes)
  - +1 more
- **disown** `(layout)`
  - `disown` is a shell built-in command used to remove jobs from the shell's job control. When you start a process in the background (using `&`), the shell keeps track of it. If you…
  - [Linux / Unix: disown Command Examples](https://www.cyberciti.biz/faq/unix-linux-disown-command-examples-usage-syntax/)
  - [How to Use Disown Command in Linux](https://phoenixnap.com/kb/disown-command-linux)
  - [Linux | Background Process Basics and Signals | & , disown, nohup](https://www.youtube.com/watch?v=OQpnQgvmbhY)
  - +1 more
- **Process Substitution** `(layout)`
  - Process substitution allows you to treat the output of a process as if it were a file. It achieves this by creating a temporary file (or using a pipe in some systems) and connecti…
  - [Process Substitution](https://tldp.org/LDP/abs/html/process-sub.html)
  - [Handy Bash feature: Process Substitution](https://medium.com/@joewalnes/handy-bash-feature-process-substitution-8eb6dce68133)
  - [Command vs. Process substitution in Bash - explaining the difference. You Suck at Programming #073](https://www.youtube.com/watch?v=f3eIK5xk4vg)

## 30. Package Management

Package management is the process of installing, updating, configuring, and removing software packages on a computer system. It provides a standardized way to handle software dependencies, ensuring that all necessary components are present and compatible. Pac…

- **apt** `(layout)`
  - `apt` (Advanced Package Tool) is a command-line package management system used primarily on Debian-based Linux distributions like Ubuntu. It simplifies the process of installing,…
  - [apt Command in Linux](https://linuxize.com/post/how-to-use-apt-command/)
  - [apt Linux Command with Examples](https://phoenixnap.com/kb/apt-linux)
  - [Linux Crash Course - The apt Command](https://www.youtube.com/watch?v=1kicKTbK768)
- **Homebrew** `(layout)`
  - Homebrew is a package manager for macOS (and Linux). It simplifies the installation of software on these operating systems by automating the process of downloading, compiling, and…
  - [brew](https://brew.sh/)
  - [How To Install and Use Homebrew on Linux](https://www.digitalocean.com/community/tutorials/how-to-install-and-use-homebrew-on-linux)
  - [Homebrew Tutorial: Simplify Software Installation on Mac Using This Package Manager](https://www.youtube.com/watch?v=SELYgZvAZbU)
- **yum** `(layout)`
  - yum (Yellowdog Updater, Modified) is a command-line package management tool for systems using the RPM Package Manager. It automates the process of installing, updating, removing,…
  - [How to install Yum on Linux](https://linuxconfig.org/how-to-install-yum-on-linux)
  - [Linux package management with YUM and RPM](https://www.redhat.com/en/blog/how-manage-packages)
- **dnf** `(layout)`
  - dnf is a package manager for RPM-based Linux distributions, serving as the successor to YUM (Yellowdog Updater, Modified). It is used to install, update, and remove software packa…
  - [Using the DNF software package manager](https://docs.fedoraproject.org/en-US/quick-docs/dnf/)
  - [Linux Crash Course - The dnf Command](https://www.youtube.com/watch?v=mL1hMBYP1bQ&t=1529s)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Shell Fundamentals

- **Bash**
  - Bash, short for Bourne Again Shell, is a command-line interpreter and a shell scripting language. It's a program that allows users to interact with the operating system by typing…
- **fish**
  - fish is a user-friendly command-line shell for UNIX-like operating systems. It focuses on providing a more interactive and discoverable experience compared to traditional shells l…
- **tcsh**
  - tcsh is an enhanced version of the C shell (csh), a Unix shell program. It's designed as an interactive login shell and a shell script command processor. tcsh provides features li…
- **ksh**
  - ksh, or the Korn shell, is an interactive command language and scripting language. It's designed to be backward-compatible with the Bourne shell (sh) while incorporating many feat…
- **PowerShell**
  - PowerShell is a cross-platform task automation and configuration management framework, consisting of a command-line shell and associated scripting language. It's built on the .NET…
- **Echo**
  - `echo` is a fundamental command-line utility used to display lines of text. It essentially prints its arguments to standard output, which is typically your terminal screen. This m…
- **rmdir**
  - `rmdir` is a command-line utility used to remove empty directories. It's a straightforward tool that helps in cleaning up directory structures by deleting directories that no long…

### View & Search

- **grep**
  - `grep` is a command-line utility used for searching plain-text data sets for lines matching a regular expression. It outputs the lines that contain the specified pattern, making i…
- **less and more**
  - `less` and `more` are command-line utilities used to view the contents of text files, one screen at a time. They allow users to navigate through the file, search for specific patt…
- **head and tail**
  - `head` and `tail` are command-line utilities used to display the beginning or end of a file, respectively. `head` shows the first few lines of a file, while `tail` shows the last…
- **Find**
  - `find` is a command-line utility for searching files and directories within a specified directory hierarchy. It allows you to locate files based on various criteria, such as name,…

### Text Transform

- **cut and paste**
  - `cut` and `paste` are command-line utilities used for manipulating text files. `cut` extracts specific sections (columns) from each line of a file based on delimiters or character…
- **Join and Split**
  - `join` and `split` are command-line utilities used for manipulating text files. `join` combines lines from two files based on a common field, creating a new file with the merged d…
- **tr Command**
  - The `tr` command in Unix-like operating systems is a command-line utility that translates or deletes characters. It reads standard input, performs the specified transformations, a…
- **sed**
  - `sed` (Stream EDitor) is a powerful command-line utility used for text transformation. It operates on a stream of text, performing operations like searching, replacing, deleting,…
- **awk**
  - `awk` is a powerful text processing tool in Unix-like operating systems. It scans input files line by line, searching for lines that match a specified pattern. When a matching lin…

### Analysis

- **wc**
  - `wc` is a command-line utility that displays the number of lines, words, and bytes (or characters) in a file. It's a simple yet powerful tool for quickly getting a summary of the…
- **Sort**
  - `sort` is a command-line utility that arranges lines of text in a specific order. It can sort alphabetically, numerically, by month, or even based on custom criteria. By default,…
- **uniq**
  - `uniq` is a command-line utility that filters adjacent matching lines from an input file (or standard input) and writes a single copy of the matching line to the output. It's prim…
- **nl**
  - `nl` is a command-line utility that numbers the lines of a file or standard input. It reads lines, adds line numbers, and writes the result to standard output. You can customize t…

### Wildcards

- **Asterisk Wildcard**
  - The asterisk (\*) is a wildcard character that represents zero or more characters. It's used in commands and file paths to match multiple files or directories based on a pattern.…
- **Wildcard Question Mark (?)**
  - The question mark (?) wildcard is a single-character wildcard. It matches exactly one occurrence of any character. This means that when used in a pattern, it will be replaced by a…
- **Square Bracket Wildcards in Shell/Bash**
  - Square brackets `[]` in shell wildcards define a character class, matching any single character _within_ the brackets. This allows you to specify a range or set of characters to m…
- **Curly Braces Wildcards**
  - Curly braces `{}` are used for multiple matches. Each string can be an exact name, or a wildcard. It will find anything that matches any of the given strings using an or relations…

### Variables

- **Environment vs. Shell Variables**
  - Environment variables are a set of dynamic named values that can affect the way running processes will behave on a computer. They are part of the environment in which a process ru…
- **Variables in Shell Scripting**
  - Variables in shell scripting are named storage locations that hold data. You can create a variable by assigning a value to a name. Printing a variable displays its stored value, a…
- **Variable Scopes**
  - Variable scope determines the region of a program where a declared variable can be accessed. It defines the visibility and lifetime of a variable. Understanding variable scope is…
- **Special Variables**
  - Special variables in shell scripting are predefined variables that automatically hold specific values related to the shell's operation or the script's execution environment. These…

### Working with Numerics

- **Expr**
  - `expr` is a command-line utility used to evaluate expressions. It can perform arithmetic operations, string manipulations, and logical comparisons. The `expr` command takes argume…
- **bc**
  - `bc` is a command-line utility for arbitrary-precision arithmetic. It allows you to perform calculations with numbers of any size and with a specified level of decimal precision,…
- **Let Command**
  - The `let` command in Bash is used to perform arithmetic operations. It allows you to evaluate arithmetic expressions and assign the result to a variable. It's a way to do integer…
- **Awk for Numeric Operations**
  - Awk is a powerful text processing tool that can also perform numeric calculations. It reads input line by line and executes a set of instructions for each line. These instructions…

### Networking

- **Ping**
  - Ping is a command-line utility used to test the reachability of a host on an Internet Protocol (IP) network. It works by sending Internet Control Message Protocol (ICMP) "echo req…
- **curl**
  - curl is a command-line tool used to transfer data with URLs. It supports various protocols like HTTP, HTTPS, FTP, and more, allowing you to download files, send data to servers, a…
- **wget**
  - `wget` is a command-line utility used to retrieve files from the internet. It supports downloading files using HTTP, HTTPS, and FTP protocols. `wget` is non-interactive, meaning i…
- **SSH**
  - SSH (Secure Shell) is a cryptographic network protocol that enables secure communication between two computers over an insecure network. It's commonly used for remote command-line…
- **scp**
  - `scp`, short for secure copy, is a command-line utility that allows you to securely transfer files between a local host and a remote host or between two remote hosts. It uses the…
- **rsync**
  - rsync is a command-line utility for efficiently transferring and synchronizing files between a computer and an external hard drive or across networked computers. It minimizes data…
- **netstat and ss**
  - `netstat` and `ss` are command-line tools used to display network connections, routing tables, interface statistics, masquerade connections, and multicast memberships. They provid…
- **ifconfig and ip Commands**
  - `ifconfig` and `ip` are command-line utilities used to configure and manage network interfaces on Unix-like operating systems. They allow you to view, configure, and control netwo…
- **zip and unzip**
  - `zip` and `unzip` are command-line utilities used for compressing and decompressing files and directories. `zip` packages files into a single archive, reducing their size and maki…

### System Monitoring

- **ps**
  - `ps` is a command-line utility that displays information about active processes running on a Linux or Unix-like operating system. It provides a snapshot of the current processes,…
- **top and htop**
  - `top` and `htop` are command-line utilities used for real-time system monitoring. They display a dynamic, ordered list of processes running on a system, along with information abo…
- **Free**
  - `free` is a command-line utility used to display the amount of free and used physical and swap memory in a system. It provides a snapshot of the memory usage at a given point in t…
- **df and du Commands**
  - `df` (disk free) and `du` (disk usage) are command-line utilities used to monitor disk space on Unix-like operating systems. `df` provides a summary of available and used disk spa…
- **Uptime**
  - Uptime is a command-line utility that displays how long the system has been running. It provides a concise summary of the current time, how long the system has been up, the number…
- **iostat and vmstat**
  - `iostat` and `vmstat` are command-line utilities used for system monitoring. `iostat` reports CPU utilization and disk I/O statistics, providing insights into storage device perfo…
- **cron and crontab**
  - cron is a time-based job scheduler in Unix-like operating systems. It allows users to schedule tasks (commands or scripts) to run automatically at specific times, dates, or interv…
- **at**
  - The `at` command in Unix-like operating systems is used to schedule commands to be executed at a specific time. It allows you to specify a time and date, and then provide a comman…

### File Compression

- **tar**
  - `tar` (Tape Archive) is a command-line utility in Unix-like operating systems used for archiving and extracting files. It combines multiple files into a single archive file, often…
- **gzip and gunzip**
  - `gzip` is a command-line utility used to compress files, reducing their size and making them easier to store or transmit. The compressed files typically have a `.gz` extension. `g…
- **bzip2 and xz**
  - `bzip2` and `xz` are command-line tools used for file compression in Unix-like operating systems. They reduce the size of files, making them easier to store and transfer. `bzip2`…

### Task Schedulling

- **Systemd Timers**
  - Systemd timers are a systemd feature that allows you to schedule tasks to run at specific times or intervals, similar to cron. They provide a more flexible and powerful alternativ…
