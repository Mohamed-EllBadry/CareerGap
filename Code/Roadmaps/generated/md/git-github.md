# Learn Git and GitHub

**Track:** `git-github`
**Type:** skill
**Source stats:** 156 content boxes, 54 content edges, 12 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Learn the Basics

A Version Control System (VCS) is a tool that helps developers manage changes to their code over time. It allows multiple versions of a project to exist simultaneously, making it easier to collaborate with others and maintain a record of all modifications.

  - [Getting Started - Installing Git](https://git-scm.com/book/en/v2/Getting-Started-Installing-Git)
  - [Creating an account on GitHub](https://docs.github.com/en/get-started/start-your-journey/creating-an-account-on-github)
  - [What is version control?](https://www.atlassian.com/git/tutorials/what-is-version-control)
  - [What is Git? Explained in 2 Minutes!](https://www.youtube.com/watch?v=2ReR1YJrNOM)

- **What is Version Control?**
  - Version control is a system that tracks changes to files over time, so developers can see who changed what and revert to earlier versions when needed. It keeps a history of every…
  - [What is Git? (Interactive Lesson)](https://inter-git.com/lessons/introduction)
  - [What is version control?](https://www.atlassian.com/git/tutorials/what-is-version-control)
  - [What is Git? Explained in 2 minutes](https://www.youtube.com/watch?v=2ReR1YJrNOM)
- **Why use Version Control?**
  - Version control lets developers track every change made to a codebase and roll back to a previous state if something breaks. It removes the need for manual backups like renamed fo…
  - [Why use Git? (Interactive Lesson)](https://inter-git.com/lessons/introduction)
  - [Benefits of using version control](https://www.techrepublic.com/article/version-control-benefits/)
  - [What is version control and why is it important?](https://start.docuware.com/blog/document-management/what-is-version-control-why-is-it-important)
- **Git vs Other VCS**
  - Git is a distributed version control system, meaning every developer has a full copy of the project history on their own machine, not just the latest snapshot. Older systems like…
  - [Git vs. Other VCS: A Comparative Analysis](https://medium.com/@pascalchinedu2000/git-vs-other-vcs-a-comparative-analysis-5cb03ad58e0e)
- **Installing Git Locally**
  - Installing Git locally means setting up the Git command-line tool on a personal machine so it can track and manage code changes. The installation process differs by operating syst…
  - [Git - Downloads](https://git-scm.com/downloads)
  - [Install Git](https://github.com/git-guides/install-git)

## 2. What is a Repository

A repository is a storage location for your project's code, documentation, and other files. It serves as a central hub for collaboration, version control, and code management. It allows multiple people to work on the same project without overwriting each othe…

  - [What is a repository? (Interactive Lesson)](https://inter-git.com/lessons/creating-repository)
  - [About repositories](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories)
  - [What is a repository?](https://www.gitkraken.com/learn/git/tutorials/what-is-a-git-repository)

- **Cloning Repositories** `(layout)`
  - Cloning a repository in Git and GitHub involves creating a local copy of a remote repository on your computer. This allows you to work on the project locally, commit changes, and…
  - [git clone](https://git-scm.com/docs/git-clone)
  - [Cloning a Repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository)
  - [Clone a Git Repository](https://www.atlassian.com/git/tutorials/setting-up-a-repository/git-clone)
  - +1 more
- **Managing Remotes** `(layout)`
  - Managing remotes involves adding, renaming, or removing the remote repositories a local project is connected to. The command `git remote add <name> <url>` links a new remote, `git…
  - [Managing remote repositories](https://docs.github.com/en/get-started/getting-started-with-git/managing-remote-repositories)
- **Pushing / Pulling Changes** `(layout)`
  - When you pull changes in Git, you're fetching and integrating changes from a remote repository into your local repository. This operation updates your local branch with the latest…
  - [Pushing commits to a remote repository](https://docs.github.com/en/get-started/using-git/pushing-commits-to-a-remote-repository)
  - [A Comprehensive Guide to git pull and git push](https://dev.to/alexmercedcoder/mastering-git-a-comprehensive-guide-to-git-pull-and-git-push-2eo3)
- **Fetch without Merge** `(layout)`
  - `git fetch` downloads new commits, branches, and tags from a remote repository without merging them into the local branch. It updates the remote-tracking branches, like `origin/ma…
  - [Git Fetch](https://git-scm.com/docs/git-fetch)
  - [Git fetch](https://www.atlassian.com/git/tutorials/syncing/git-fetch)
  - [Git Fetch | What is Git Fetch and How to Use it | Learn Git](https://www.youtube.com/watch?v=uEEcw1s_wWk)

## 3. Branching Basics

Branches in Git serve as separate lines of development that allow multiple features or changes to be worked on simultaneously without affecting the main codebase. With branches, you can create isolated environments for different tasks, collaborate with others…

  - [Git Branching - Basic Branching and Merging](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging)
  - [Learn Git Branching](https://learngitbranching.js.org/)
  - [Git Branches Tutorial](https://www.youtube.com/watch?v=e2IbNHi4uCI)

- **Creating Branch**
  - Creating a branch in Git is a fundamental part of working with version control, allowing you to work on different features or fixes without affecting the main codebase. You can cr…
  - [Git branch documentation](https://git-scm.com/docs/git-branch)
  - [Git branch](https://www.atlassian.com/git/tutorials/using-branches)
- **Renaming Branch** `(layout)`
  - Renaming a branch in Git means changing the name of a branch to something different while preserving its history and the commits it contains. The branch itself remains the same in…
  - [Renaming a Branch - GitHub Docs](https://docs.github.com/github/administering-a-repository/renaming-a-branch)
  - [Git Rename Branch – How to Change a Local Branch Name](https://www.freecodecamp.org/news/git-rename-branch-how-to-change-a-local-branch-name/)
- **Deleting Branch** `(layout)`
  - Deleting a Git branch means removing a line of development from your Git repository. A branch in Git is essentially a pointer to a specific commit, representing an independent lin…
  - [Creating and deleting branches within your repository](https://docs.github.com/articles/creating-and-deleting-branches-within-your-repository)
  - [How to Delete a Git Branch Both Locally and Remotely](https://www.freecodecamp.org/news/how-to-delete-a-git-branch-both-locally-and-remotely/)
- **Checkout Branch** `(layout)`
  - In Git, to "checkout" from a branch means to switch your working directory to that branch, making it the active branch. This updates your files to match the state of that branch a…
  - [git-checkout](https://git-scm.com/docs/git-checkout)
  - [git-commands-checkout](https://www.git-tower.com/learn/git/commands/git-checkout)
  - [Git Checkout. Different ways of using the checkout command in the Git Project](https://youtu.be/h_PIHOFUYuw?si=tebKCCb5U3ues0Io)
- **Merging Basics** `(layout)`
  - A merge in Git is the process of combining changes from one branch into another. When you want to integrate updates from one branch (the source) into another branch (the target),…
  - [Git Branching - Basic Merging](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging#:~:text=into%20master%20later.-,Basic%20Merging,-Suppose%20you%E2%80%99ve%20decided)
  - [Git merge](https://www.atlassian.com/git/tutorials/using-branches/git-merge)
  - [git merge, step by step (Interactive Lesson)](https://gitualize.com/commands/git-merge)

## 4. GitHub Essentials

GitHub Essentials covers the core features needed to start using GitHub as a collaboration platform on top of Git. This includes creating an account, understanding the interface, setting up a profile, and creating repositories. These basics form the starting…

  - [GitHub Essentials - Microsoft](https://learn.microsoft.com/en-us/contribute/content/git-github-fundamentals)
  - [Hello World](https://docs.github.com/en/get-started/start-your-journey/hello-world)

- **Creating Account**
  - To get started with GitHub, you'll need to create a free personal account on [GitHub.com](http://GitHub.com) and verify your email address. Every person who uses [GitHub.com](http…
  - [Creating an Account on GitHub](https://docs.github.com/en/get-started/start-your-journey/creating-an-account-on-github)
- **GitHub Interface** `(layout)`
  - The GitHub interface is the web-based dashboard used to navigate repositories, pull requests, issues, and account settings. It includes a repository view showing files and commit…
  - [GitHub Desktop App](https://github.com/apps/desktop)
  - [Getting Started with GitHub](https://digital.gov/resources/an-introduction-github/)
- **Setting up Profile** `(layout)`
  - Setting up a GitHub profile involves adding a profile picture, bio, location, and links to personal or professional sites. A well-configured profile helps other developers and pot…
  - [Setting up your profile](https://docs.github.com/en/get-started/start-your-journey/setting-up-your-profile)
  - [GitHub Profile Readme](https://www.youtube.com/watch?v=KhGWbt1dAKQ)
- **Profile Readme**
  - A profile README is a special repository named after a GitHub username that displays custom content directly on the user's profile page. It uses standard Markdown, so developers c…
  - [Managing your Profile README](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-github-profile/customizing-your-profile/managing-your-profile-readme)
  - [GitHub Profile README](https://www.youtube.com/watch?v=KhGWbt1dAKQ)
- **Creating Repositories** `(layout)`
  - Creating a Git repository means setting up a system to track changes in your project's files over time. This is crucial for version control, allowing you to manage, review, and co…
  - [Quickstart for repositories - GitHub Docs](https://docs.github.com/en/repositories/creating-and-managing-repositories/quickstart-for-repositories)
- **Private vs Public**
  - A public repository is visible to anyone on GitHub and can be cloned or viewed by other users, while a private repository restricts access to the owner and any collaborators expli…
  - [About project visibility](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories#about-repository-visibility)
- **Commit Messages** `(layout)`
  - A Git commit message is a brief explanation of the changes introduced in a particular commit. It helps others (and your future self) understand the purpose of the changes and the…
  - [How to Write Better Git Commit Messages](https://www.freecodecamp.org/news/how-to-write-better-git-commit-messages/)
  - [Writing good commit messages](https://www.theodinproject.com/lessons/foundations-commit-messages)
  - [Write git commit messages like a PRO with Conventional Commits](https://youtu.be/OJqUWvmf4gg?si=Fgl3isZpP13jYXHP)
  - +1 more

## 5. Git Remotes

A remote is a version of a repository hosted somewhere other than the local machine, such as on GitHub. Remotes let developers push their local commits to a shared location and pull down changes made by others. A repository can have multiple remotes, though m…

  - [About Remote Repositories](https://docs.github.com/en/get-started/getting-started-with-git/about-remote-repositories)
  - [What is a Remote Repository? \[Beginner Git Tutorial\]](https://www.youtube.com/watch?v=Lb4yvfrX_7I)

*No subtopics.*

## 6. Merge Strategies

Merge strategies are the different approaches Git offers for combining changes from one branch into another. Options include a standard merge that preserves full history, a squash merge that condenses all commits into one, and a rebase that replays commits on…

  - [Git Merge Strategies](https://git-scm.com/docs/merge-strategies)
  - [Git Merge Options](https://www.atlassian.com/git/tutorials/using-branches/merge-strategy)

- **Fast-Forward vs Non-FF**
  - A fast-forward merge happens when the target branch has no new commits since the feature branch was created, so Git simply moves the branch pointer forward without creating a new…
  - [Git Fast-Forward VS Non-Fast-Forward](https://leimao.github.io/blog/Git-Fast-Forward-VS-Non-Fast-Forward/)
  - [Difference between a git fast forward and no fast forward](https://gist.github.com/moraisaugusto/1fa02c49b6d9833fcdf665505595ac2e)
  - [GIT Fast Forward Visualized](https://youtu.be/DN1fNYoJgDw?si=_TZKACj4SCOuESGm)
  - +1 more
- **Squash**
  - Squashing in Git, refers to the process of combining multiple commits into a single commit. This is often done to create a cleaner and more concise commit history, especially befo…
  - [Git Squash Commits](https://www.freecodecamp.org/news/git-squash-commits/)
  - [How to Squash Commits in Git](https://medium.com/iosnesia/how-to-squash-commits-in-git-e73a41248211)
  - [GIT Tutorial - How to Squash Commits](https://youtu.be/viY1BbKZhSI?si=kORsEzQvCRFGauQa)
- **Handling Conflicts**
  - When multiple developers work on the same project simultaneously, conflicts can arise during the merging process. This occurs when changes made by different individuals overlap or…
  - [Resolving a merge conflict using the command line](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/resolving-a-merge-conflict-using-the-command-line)
  - [Resolve merge conflicts in Visual Studio](https://learn.microsoft.com/en-us/visualstudio/version-control/git-resolve-conflicts?view=vs-2022)
  - [Resolve Git MERGE CONFLICTS: The Definitive Guide](https://www.youtube.com/watch?v=Sqsz1-o7nXk)
- **Cherry Picking Commits**
  - Cherry-picking in Git allows you to apply a specific commit from one branch to another, without merging the entire branch. This is useful when you want to bring in a specific feat…
  - [git-cherry-pick docs](https://git-scm.com/docs/git-cherry-pick)
  - [Git Cherry Pick](https://www.atlassian.com/git/tutorials/cherry-pick)
  - [git cherry-pick, step by step (Interactive Lesson)](https://gitualize.com/commands/git-cherry-pick)
  - +1 more
- **Branch Naming** `(layout)`
  - Branch naming conventions give structure to how branches are labeled, often including a prefix like `feature/`, `bugfix/`, or `hotfix/` followed by a short description. Consistent…
  - [Naming conventions for Git Branches — a Cheatsheet](https://medium.com/@abhay.pixolo/naming-conventions-for-git-branches-a-cheatsheet-8549feca2534)
  - [Git Branching Naming Convention: Best Practices to Follow](https://phoenixnap.com/kb/git-branch-name-convention)
- **PR Guidelines** `(layout)`
  - Pull request guidelines are the conventions a project sets for how contributions should be submitted, often documented in a `CONTRIBUTING.md` file. They typically cover expectatio…
  - [Best Practices for Pull Requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/getting-started/best-practices-for-pull-requests)
  - [Pull Request Guidelines](https://opensource.creativecommons.org/contributing-code/pr-guidelines/)
- **Code Reviews** `(layout)`
  - A code review is the process of examining proposed changes in a pull request before they get merged, checking for bugs, style issues, or design concerns. Reviewers can leave comme…
  - [A practical guide for better, faster code reviews](https://github.com/mawrkus/pull-request-review-guide)
  - [How to improve code with code reviews](https://github.com/resources/articles/software-development/how-to-improve-code-with-code-reviews)

## 7. Collaboration on GitHub

Collaboration on GitHub is a powerful way for multiple people to work together on the same project, using Git as the version control system. GitHub provides various tools and workflows that make collaboration efficient and organized.

  - [How to collaborate in a GitHub project](https://gist.github.com/neklaf/9002d3acccf6b6e448db5c4c4e8764c0)
  - [Best Practices for collaborating in github](https://www.gitkraken.com/blog/collaborate-on-github)
  - [Working with GitHub in VS Code](https://code.visualstudio.com/docs/sourcecontrol/github)

*No subtopics.*

## 8. Documentation

Documentation covers the written materials that explain how a project works, how to use it, and how to contribute to it. This includes README files, wikis, and citation files, all of which help users and contributors understand a repository without needing to…

  - [How to Manage Documentation in a GitHub Repository: A Guide for Junior Developers](https://dev.to/mochafreddo/how-to-manage-documentation-in-a-github-repository-a-guide-for-junior-developers-pgo)

- **Markdown** `(layout)`
  - Markdown is a lightweight markup language used to format text with plain, readable syntax, like using asterisks for bold or a hash symbol for headings. GitHub renders Markdown aut…
  - [Basic writing and formatting syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
  - [Markdown Cheatsheet](https://github.com/adam-p/markdown-here/wiki/Markdown-Cheatsheet)
- **Project Readme** `(layout)`
  - A README is the first file most people see when visiting a repository, typically explaining what the project does, how to install it, and how to use it. It's written in Markdown a…
  - [About READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)
  - [How to write a good README](https://bulldogjob.com/readme/how-to-write-a-good-readme-for-your-github-project)
- **GitHub Wikis** `(layout)`
  - A GitHub wiki is a separate space attached to a repository for writing longer-form documentation, tutorials, or notes that don't belong in the main README. Wikis support Markdown…
  - [About Wikis](https://docs.github.com/en/communities/documenting-your-project-with-wikis/about-wikis)
  - [Documenting your project with Wikis](https://docs.github.com/en/communities/documenting-your-project-with-wikis)
- **CITATION files**
  - You can add a CITATION.cff file to the root of a repository to let others know how you would like them to cite your work. The citation file format is plain text with human- and ma…
  - [CITATION Files Documentation](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files)

## 9. Git Stash Basics

Git stash temporarily saves uncommitted changes so the working directory can be cleaned without committing incomplete work. The command `git stash` saves the current changes and reverts the working directory to match the last commit, while `git stash pop` res…

  - [Git stash](https://www.atlassian.com/git/tutorials/saving-changes/git-stash)
  - [A practical guide to using the git stash command](https://opensource.com/article/21/4/git-stash)
  - [git stash, step by step (Interactive Lesson)](https://gitualize.com/commands/git-stash)

*No subtopics.*

## 10. Working in a Team

Working in a team on GitHub involves managing shared access, roles, and communication across multiple contributors on the same project. This includes adding collaborators or members, organizing people into GitHub organizations, and structuring them into teams…

  - [Getting Started with Teams](https://docs.github.com/en/get-started/onboarding/getting-started-with-github-team)
  - [GitHub Team Docs](https://docs.github.com/organizations/organizing-members-into-teams/about-teams)

- **Collaborators / Members** `(layout)`
  - In GitHub, collaborators and members refer to individuals who contribute to or have access to your repository. Collaborators are users who have been granted permission to contribu…
  - [REST API endpoints for collaborators](https://docs.github.com/en/rest/collaborators/collaborators?apiVersion=2022-11-28)
  - [Inviting collaborators to a personal repository](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-access-to-your-personal-repositories/inviting-collaborators-to-a-personal-repository)
- **GitHub Organizations** `(layout)`
  - A GitHub organization is a shared account used by companies or groups to manage multiple repositories, members, and teams under one umbrella. It allows centralized billing, permis…
  - [About Organizations](https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/about-organizations)
  - [Set up a GitHub Organization](https://www.youtube.com/watch?v=XowSSIhJFuk)
- **Teams within Organization** `(layout)`
  - Teams within a GitHub organization group members together to manage permissions more efficiently across multiple repositories. Instead of granting access to each person individual…
  - [Organizing Members into Teams](https://docs.github.com/en/organizations/organizing-members-into-teams)
  - [Best Practices for Organizations and Teams using GitHub Enterprise Cloud](https://github.blog/enterprise-software/devops/best-practices-for-organizations-and-teams-using-github-enterprise-cloud/)

## 11. GitHub Projects

GitHub Projects is a built-in project management tool that lets teams organize issues and pull requests into boards, tables, or timelines. It supports custom fields, automation rules, and different views to track work across one or multiple repositories. Team…

  - [About Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects)
  - [How to use Projects Roadmap](https://www.youtube.com/watch?v=D80u__nYYWw)

- **Contribution Guidelines** `(layout)`
  - Contribution guidelines are essential for collaborative projects on GitHub as they help streamline collaboration, set expectations for contributions, and maintain the project's qu…
  - [Setting Guidelines for Repository Contributors](https://docs.github.com/articles/setting-guidelines-for-repository-contributors)
  - [Contributing Guidelines](https://github.blog/news-insights/contributing-guidelines/)
  - [Contributing Guides: A Template](https://github.com/nayafia/contributing-template)
  - +1 more
- **Clean Git History** `(layout)`
  - A clean Git history means commits are logically organized, well described, and free of unnecessary noise like "fix typo" or "WIP" messages. Techniques like squashing commits, reba…
  - [Clean GIT history — a Step by Step Guide](https://medium.com/@catalinaturlea/clean-git-history-a-step-by-step-guide-eefc0ad8696d)
  - [Git Best Practice Tip: Clean Commit History](https://youtu.be/bZpiVijzd2g?si=8lJTlR3LfY9ZUd77)
- **Project Planning**
  - Project planning in GitHub Projects involves setting up boards, defining custom fields, and organizing tasks into a workflow that reflects how a team operates. This can include se…
  - [Project planning for developers](https://github.com/features/issues)
  - [GitHub Project Management](https://www.youtube.com/watch?v=oPQgFxHcjAw)
- **Kanban Boards** `(layout)`
  - A Kanban board is a visual layout that organizes tasks into columns representing different stages, such as "To Do," "In Progress," and "Done." Items move across columns as their s…
  - [Projects - Boards - Changing the layout of a view](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/changing-the-layout-of-a-view)
  - [GitHub Project Management - Create GitHub Project Board & Automations](https://www.youtube.com/watch?v=oPQgFxHcjAw)
- **Roadmaps** `(layout)`
  - GitHub Roadmaps are a feature that helps you visualize and organize plans for your projects, allowing you to create a high-level view of milestones and goals, and collaborate on p…
  - [Customizing the Roadmap Layout](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-roadmap-layout)
  - [Learn how to use Project Roadmaps - GitHub Checkout](https://www.youtube.com/watch?v=D80u__nYYWw)
- **Automations** `(layout)`
  - To add automation to your GitHub project, use built-in workflows that can trigger actions such as setting fields on item changes or archiving items meeting specific criteria, and…
  - [Automating your project](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project)
  - [GitHub Project Management - Create GitHub Project Board & Automations](https://www.youtube.com/watch?v=oPQgFxHcjAw&t=600s)

## 12. History

The history of a Git repository is a record of all commits made over time, including changes to files, commit messages, and metadata. This history is stored as a series of snapshots, with each commit representing a new version of the codebase.

  - [Git Basics - Viewing the Commit History](https://git-scm.com/book/en/v2/Git-Basics-Viewing-the-Commit-History)

- **Linear vs Non-Linear**
  - A linear history means commits follow a single, straight sequence with no branching or merging, often achieved through rebasing instead of merging. A non-linear history includes b…
  - [Linear vs Non-Linear History](https://idiv-biodiversity.github.io/git-knowledge-base/linear-vs-nonlinear.html)
  - [Linear git history - Part I](https://jun-sheng.medium.com/linear-git-history-part-i-b97184dde252#:~:text=The%20benefit%20of%20having%20a%20linear%20git%20history&text=It%20is%20easier%20to%20understand,bisect%20to%20track%20a%20bug.)
- **HEAD**
  - The `HEAD` file is at the core of how Git knows the SHA-1 of the last commit when running commands like `git branch <branch>`. It serves as a symbolic reference, pointing to the c…
  - [Git Internals - Git References - The HEAD](https://git-scm.com/book/en/v2/Git-Internals-Git-References#:~:text=want%20to%20create.-,The%20HEAD,-The%20question%20now)
  - [Learn Git Essentials: Head & Detached Head](https://www.youtube.com/watch?v=HvDjbAa9ZsY)
- **Detached HEAD**
  - A detached HEAD state occurs when HEAD points directly to a specific commit instead of a branch, typically after checking out a commit hash or tag. Any new commits made in this st…
  - [How to resolve detached HEAD state in Git](https://graphite.dev/guides/how-to-resolve-detached-head-state-in-git)
  - [Head & Detached Head](https://www.youtube.com/watch?v=HvDjbAa9ZsY)
- **git log options**
  - `git log` accepts many options to customize how commit history is displayed, such as `--oneline` for a condensed view or `--graph` to visualize branching and merging. Filters like…
  - [Git Log](https://git-scm.com/docs/git-log)
  - [Git Log Cheatsheet](https://elijahmanor.com/blog/git-log)
- **git revert** `(layout)`
  - `git revert` creates a new commit that undoes the changes made by a previous commit, without altering existing history. This makes it a safe way to undo changes on a branch that o…
  - [Git Revert](https://medium.com/@meghasharmaa704/git-revert-84727b543c17)
  - [git revert, step by step (Interactive Lesson)](https://gitualize.com/commands/git-revert)
  - [Git Revert - Visualised](https://www.youtube.com/watch?v=XJqQPNudPSY)

## 13. Undoing Changes

Undoing changes in Git covers the different ways to reverse modifications, whether they're uncommitted, staged, or already committed. Depending on the situation, developers might use `git checkout` to discard local edits, `git reset` to unstage or remove comm…

  - [Undoing Changes](https://git-scm.com/book/en/v2/Git-Tools-Reset-Demystified)
  - [Undo Anything in Git](https://github.blog/open-source/git/how-to-undo-almost-anything-with-git/)
  - [Undoing Changes in Git](https://www.atlassian.com/git/tutorials/undoing-changes)

- **--soft**
  - `git reset --soft` moves the branch pointer to a specified commit while leaving the staging area and working directory untouched. This means all changes from the undone commits re…
  - [--soft documentation](https://git-scm.com/docs/git-reset#Documentation/git-reset.txt---soft)
- **--hard**
  - `git reset --hard` moves the branch pointer to a specified commit and resets both the staging area and working directory to match it exactly. Any changes in commits after that poi…
  - [--hard documentation](https://git-scm.com/docs/git-reset#Documentation/git-reset.txt---hard)
- **git reset**
  - Git reset is a command that allows you to "undo" or reset your current branch to a previous state by moving its HEAD pointer, effectively discarding changes made since then. When…
  - [git reset](https://www.atlassian.com/git/tutorials/undoing-changes/git-reset)
  - [git reset, step by step (Interactive Lesson)](https://gitualize.com/commands/git-reset)
  - [Git Reset | How to Use Git Reset | Learn Git](https://www.youtube.com/watch?v=s1idhUiCk38)
- **--mixed**
  - When using mixed mode, the HEAD pointer is moved to the specified commit. However, files in your working directory remain as they were before the reset. The staging area (index) i…
  - [--mixed documentation](https://git-scm.com/docs/git-reset#Documentation/git-reset.txt---mixed)
- **commit-msg** `(layout)`
  - The commit-msg hook is a client-side hook that runs after you enter a commit message, but before the commit is finalized in your repository. It's typically used to validate or mod…
  - [A Git-Hook for Commit Messages Validation - No Husky, Just JS](https://dev.to/mbarzeev/a-git-hook-for-commit-messages-validation-no-husky-just-js-1hni)
  - [Git Hooks Made Easy: Create a Custom 'commit-msg' Hook Script](https://www.youtube.com/watch?v=yH1lBm5t97s)

## 14. Viewing Diffs

Viewing diffs in Git is crucial for understanding the changes made to your code. This is especially important when collaborating with others or reviewing your own work over time. Diffs show you exactly what lines have been added, modified, or removed between…

  - [Git Diff Documentation](https://git-scm.com/docs/git-diff)
  - [Git Diff](https://www.atlassian.com/git/tutorials/saving-changes/git-diff)

- **Between Commits**
  - To compare two specific commits in your Git history, use git diff followed by the hashes of the commits. This will show you the changes made between those two points, including ad…
  - [Comparing changes with Git diff](https://refine.dev/blog/git-diff-command/)
  - [Git Diff 2 Different Commits, Tags or Branches](https://www.youtube.com/watch?v=uq5VWPDCtFo)
- **Between Branches**
  - When comparing the differences between two branches, such as a feature branch and its upstream parent branch, use `git diff <branch1>..<branch2>`. This command displays the change…
  - [How to compare branches in Git diff](https://scribehow.com/shared/How_to_Compare_Branches_in_GitHub__xsotezV-S1O-GL0PquqJwQ)
  - [How can I see the differences between two branches?](https://stackoverflow.com/questions/9834689/how-can-i-see-the-differences-between-two-branches)
- **Staged Changes**
  - To view the changes you've staged with `git add`, but not yet committed, use `git diff --cached`. This command compares the staged files against their original versions in the rep…
  - [What does Staged Changes mean in Git?](https://dillionmegida.com/p/staged-changes-in-git/)
  - [What are Staged Changes in Git?](https://www.youtube.com/watch?v=HyeNfWZBut8)
- **Unstaged Changes**
  - For changes that are not yet staged with `git add`, such as untracked new files or modified existing ones , use `git diff`. This command compares your working directory (your curr…
  - [What are unstaged changes in GitHub?](https://stackoverflow.com/questions/10954329/whats-the-unstaged-changes-in-github)
  - [How to unstage files in Git](https://www.git-tower.com/learn/git/faq/git-unstage)

## 15. Rewriting History

Rewriting history refers to Git operations that change existing commits rather than adding new ones on top, such as amending a commit message or rebasing a series of commits. These operations alter commit hashes, which can cause issues for anyone who already…

  - [Git Tools - Rewriting History](https://git-scm.com/book/en/v2/Git-Tools-Rewriting-History)
  - [Methods of Rewriting History in Git](https://www.atlassian.com/git/tutorials/rewriting-history)

- **git commit --amend**
  - `git commit --amend` is a command used to modify the most recent commit in your repository's history by updating its message, adding or removing files, or changing the commit's me…
  - [Changing a commit message](https://docs.github.com/en/enterprise-cloud@latest/pull-requests/committing-changes-to-your-project/creating-and-editing-commits/changing-a-commit-message)
  - [Rewriting history](https://www.atlassian.com/git/tutorials/rewriting-history)
  - [Git Amend Tutorial: Rewrite Git History](https://www.youtube.com/watch?v=q53umU5vMkk)
- **git rebase**
  - Git rebase is a powerful command in Git that allows you to integrate changes from one branch into another. Unlike git merge, which creates a new commit to combine the histories of…
  - [Git - git-rebase Documentation](https://git-scm.com/docs/git-rebase)
  - [git rebase](https://www.atlassian.com/git/tutorials/rewriting-history/git-rebase)
  - [git rebase, step by step (Interactive Lesson)](https://gitualize.com/commands/git-rebase)
  - +2 more
- **git filter-branch**
  - `git filter-branch` rewrites a large portion of a repository's history, often used to remove sensitive files or restructure the project after the fact. It applies a filter across…
  - [git filter-branch](https://git-scm.com/docs/git-filter-branch)
  - [git filter-repo](https://github.com/newren/git-filter-repo)
  - [Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)
- **git push --force**
  - `git push --force` overwrites the remote branch's history with the local branch's history, even if they've diverged. This is necessary after rewriting local commits, like through…
  - [Git Push Force](https://www.gitkraken.com/learn/git/problems/git-push-force)
  - [How to force push to GitHub?](https://www.youtube.com/watch?v=wgXbfLn-zkI)

## 16. Submodules

A submodule is a Git repository embedded inside another repository as a subdirectory, keeping its own separate history. It allows a project to include and track a specific version of another project without merging their codebases together. Submodules are com…

  - [Git Submodules](https://git-scm.com/book/en/v2/Git-Tools-Submodules)
  - [Git Submodules Tutorial](https://www.atlassian.com/git/tutorials/git-submodule)

- **What and Why use?** `(layout)`
  - Submodules let a project reference another Git repository at a specific commit, rather than copying its code directly into the main project. This is useful when multiple projects…
  - [Git Submodules: Core Concept, Workflows, and Tips](https://www.atlassian.com/git/tutorials/git-submodule)
  - [Git Submodules Tutorial](https://www.youtube.com/watch?v=gSlXo2iLBro)
- **Adding / Updating**
  - To add a submodule to a repository, use `git submodule add https://github.com/user/submodule-repo.git`, which is the typical format for specifying the URL of the submodule reposit…
  - [Git submodules](https://www.atlassian.com/git/tutorials/git-submodule)
  - [Working with submodules](https://github.blog/open-source/git/working-with-submodules/)

## 17. Git Patch

In Git, a patch is a file that contains a set of changes made to a project's codebase. It's essentially a diff (difference) file that shows the modifications between two versions of a commit or a branch. However, despite its usefulness in certain contexts, th…

  - [Git Patch](https://www.gitkraken.com/learn/git/git-patch)
  - [How to generate and apply patches with git?](https://gist.github.com/nepsilon/22bc62a23f785716705c)

- **Git Reflog** `(layout)`
  - A reflog, or reference log, records recent updates to local references such as HEAD and branch tips. It can help you find a commit after a reset or branch switch. Find the entry w…
  - [Git - git-reflog Documentation](https://git-scm.com/docs/git-reflog)
  - [What is the Git Reflog? | Learn Version Control with Git](https://www.git-tower.com/learn/git/faq/what-is-git-reflog)
  - [Learn Git Essentials 12: Git Reflog](https://youtu.be/RVu8lpS7JFY?si=eNGBpsYfHtlyPClj)
  - +2 more

## 18. Tagging

Tagging marks a specific commit as significant, typically used to denote release versions like `v1.0.0`. Unlike branches, tags don't move as new commits are added, so they act as a fixed reference point in history. Tags can be lightweight, just a name pointin…

  - [Git Basics - Tagging](https://git-scm.com/book/en/v2/Git-Basics-Tagging)

- **Managing Tags**
  - Managing tags involves creating, listing, and deleting tags within a repository. The command `git tag <name>` creates a lightweight tag, while `git tag -a <name> -m "message"` cre…
  - [Git Basics - Tagging](https://git-scm.com/book/en/v2/Git-Basics-Tagging)
  - [Git — Use Tags for Versioning and Release Management](https://medium.com/@KeyurRamoliya/git-use-tags-for-versioning-and-release-management-09aca9631eee)
- **Pushing Tags**
  - Pushing tags in Git is the process of sharing your local tags with a remote repository. Tags in Git are used to mark specific points in the repository's history, typically to sign…
  - [Tagging in git](https://git-scm.com/book/en/Git-Basics-Tagging)
  - [How to Push Git Tags to Remote](https://kodekloud.com/blog/how-to-push-git-tags-to-remote/)
  - [Git Push Tag to Remote Guide](https://phoenixnap.com/kb/git-push-tag)
- **Checkout Tags**
  - Tags in Git are typically used to mark specific points in history, such as a release version. Checking out a tag means switching your working directory to the state of the reposit…
  - [How To Checkout Git Tags](https://devconnected.com/how-to-checkout-git-tags/)
  - [What is git tag, How to create tags & How to checkout git remote tag(s)](https://stackoverflow.com/questions/35979642/what-is-git-tag-how-to-create-tags-how-to-checkout-git-remote-tags)
  - [Git Tag Tutorial | Create, Checkout, and Delete Git Tags | Learn Git](https://youtu.be/spkUevg1NqM?si=UXRwJEOI6bpN30nM)
- **What are these?** `(layout)`
  - GitHub Actions lets developers automate tasks that happen in response to events in a repository, such as pushing code or opening a pull request. Instead of manually running tests…
  - [Understanding GitHub Actions](https://docs.github.com/en/actions/learn-github-actions/understanding-github-actions)
  - [GitHub Actions Tutorial - Basic Concepts and CI/CD Pipeline with Docker](https://www.youtube.com/watch?v=R8_veQiYBjI)
- **GitHub Releases**
  - A GitHub release packages a specific tag along with release notes, binaries, or other downloadable assets. It gives users a clear, versioned snapshot of the project they can downl…
  - [About Releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)
  - [REST API endpoints for releases](https://docs.github.com/en/rest/releases/releases?apiVersion=2022-11-28)
- **YAML Syntax** `(layout)`
  - GitHub Actions workflows are written in YAML, a human-readable format that uses indentation to represent structure instead of brackets or tags. A workflow file defines keys like `…
  - [YAML](https://yaml.org/)
  - [YAML Cheatsheet](https://cheatsheets.zip/yaml)
  - [What is YAML?](https://circleci.com/blog/what-is-yaml-a-beginner-s-guide/)
  - +1 more

## 19. Git hooks

Git hooks are scripts that run automatically at specific points in the Git workflow, such as before a commit or after a push. They live in the `.git/hooks` directory and can be written in any scripting language the system supports. Hooks are commonly used to…

  - [Customizing Git - Git Hooks](https://git-scm.com/book/en/v2/Customizing-Git-Git-Hooks)
  - [Git hooks](https://www.atlassian.com/git/tutorials/git-hooks)
  - [What are GitHooks? Explained in 5 minutes](https://www.youtube.com/watch?v=1OFiiPretCM)

- **What and Why?**
  - Git hooks let developers automate tasks or enforce rules at key points in the Git workflow, such as validating a commit message or running a linter before code gets committed. The…
  - [Git Hooks](https://www.atlassian.com/git/tutorials/git-hooks)
  - [What are Git Hooks?](https://www.youtube.com/watch?v=1OFiiPretCM)
- **Client vs Server Hooks** `(layout)`
  - Like many other Version Control Systems, Git has a way to fire off custom scripts when certain important actions occur. There are two groups of these hooks: client-side and server…
  - [Git Hooks](https://git-scm.com/book/en/v2/Customizing-Git-Git-Hooks#:~:text=There%20are%20two%20groups%20of,for%20all%20sorts%20of%20reasons.)
  - [Git Hooks: The Powerful Tool You're Probably Not Using](https://dev.to/algodame/git-hooks-the-powerful-tool-youre-probably-not-using-but-should-be-1lec)
  - [Client vs Server Hooks](https://youtu.be/egfuwOe8nXc?si=IkbLCr-3eGE9x6cY)

## 20. GitHub CLI

GitHub CLI, or `gh`, is a command-line tool that lets developers interact with GitHub directly from the terminal instead of the web interface. It supports common tasks like creating repositories, managing issues, and opening pull requests without switching co…

  - [GitHub CLI Docs](https://cli.github.com/)
  - [What is the GitHub CLI?](https://www.youtube.com/watch?v=uy_PEGgUF4U)

- **Installation and Setup** `(layout)`
  - Installing GitHub CLI involves downloading the `gh` tool through a package manager like Homebrew, apt, or winget, depending on the operating system. After installation, running `g…
  - [GitHub CLI - Installation](https://github.com/cli/cli?tab=readme-ov-file#installation)
  - [GitHub CLI - Release](https://github.com/cli/cli/releases/)
  - [GitHub CLI Quickstart](https://docs.github.com/en/github-cli/github-cli/quickstart)
- **Git Bisect** `(layout)`
  - Git Bisect is an interactive tool used to identify which commit in your project's history introduced a bug or regression. You start by identifying two commits: one where the issue…
  - [Git Bisect](https://git-scm.com/docs/git-bisect)
  - [Using git bisect to find the faulty commit](https://dev.to/alvesjessica/using-git-bisect-to-find-the-faulty-commit-25gf)
  - [Git Bisect | How to use Git Bisect | Learn Git](https://www.youtube.com/watch?v=z-AkSXDqodc)
- **Repository management** `(layout)`
  - GitHub CLI supports repository management commands like `gh repo create`, `gh repo clone`, and `gh repo view`, letting developers manage repositories without leaving the terminal.…
  - [gh repo](https://cli.github.com/manual/gh_repo)
  - [Efficient GitHub Operations: Simplifying Repository Management using GitHub CLI](https://dev.to/yutee_okon/efficient-github-operations-simplifying-repository-management-using-github-cli-190l)
  - [GitHub CLI (gh) - How to manage repositories more efficiently](https://www.youtube.com/watch?v=BII6ZY2Rnlc)
- **Git Worktree** `(layout)`
  - Git worktree allows multiple branches to be checked out simultaneously in separate directories, all linked to the same repository. Running `git worktree add <path> <branch>` creat…
  - [Git Worktree](https://www.gitkraken.com/learn/git/git-worktree)
  - [Manage Branches easily using Git Worktree](https://www.youtube.com/watch?v=cRunWRC8ye0)
- **Issue Management** `(layout)`
  - GitHub CLI allows creating, listing, and closing issues directly from the terminal using commands like `gh issue create` and `gh issue list`. Filters can narrow results by label,…
  - [gh issue](https://cli.github.com/manual/gh_issue)
  - [Manage GitHub Issues From The Command Line Using GitHub CLI](https://www.youtube.com/watch?v=nuCQiP41jU0)
- **Pull Requests** `(layout)`
  - GitHub CLI supports the full pull request workflow from the terminal, including creating one with `gh pr create`, reviewing changes with `gh pr diff`, and merging with `gh pr merg…
  - [gh pr](https://cli.github.com/manual/gh_pr)
  - [Use GitHub CLI For Command Line Pull Request Management](https://www.youtube.com/watch?v=Ku9_0Mftiic)
- **Use in Automation** `(layout)`
  - GitHub CLI can be used inside scripts or CI/CD pipelines to automate tasks like creating releases, commenting on issues, or triggering workflows. Because it supports authenticatio…
  - [GitHub CLI documentation](https://cli.github.com/manual/)
  - [Automating your workflow with GitHub CLI](https://github.blog/2021-03-11-scripting-with-github-cli/)

## 21. GitHub Actions

GitHub Actions is a CI/CD platform built into GitHub that automates tasks like testing, building, and deploying code in response to repository events. Workflows are defined in YAML files stored in the `.github/workflows` directory and can run on GitHub-hosted…

  - [Microsoft Learn: Introduction to GitHub Actions](https://learn.microsoft.com/en-us/collections/n5p4a5z7keznp5)
  - [YouTube: GitHub Actions Playlist](https://www.youtube.com/watch?v=-hVG9z0fCac&list=PLArH6NjfKsUhvGHrpag7SuPumMzQRhUKY&pp=iAQB)
  - [GitHub Actions](https://docs.github.com/en/actions)
  - [What are GitHub Actions](https://www.youtube.com/watch?v=URmeTqglS58)

- **Usecases**
  - Common use cases for GitHub Actions include running automated tests on every pull request, building and deploying applications, publishing packages, and sending notifications. It…
  - [GitHub Actions Documentation](https://docs.github.com/en/actions)
  - [How GitHub Actions 10x my productivity](https://www.youtube.com/watch?v=yfBtjLxn_6k)
- **Workflow Triggers** `(layout)`
  - Workflow triggers are events that initiate a GitHub Actions workflow. They can be scheduled, triggered by code changes, or manually initiated. This allows for automation of tasks…
  - [GitHub Actions Documentation](https://docs.github.com/en/actions)
  - [GitHub Actions Triggers](https://docs.github.com/en/actions/reference/events-that-trigger-workflows)
- **Workflow Expressions** `(layout)`

## 22. GitHub API

The GitHub API is a powerful tool that allows developers to interact with the GitHub platform programmatically. It provides access to various GitHub features, such as user data, repository information, and commit history, through both REST and GraphQL interfa…

  - [GitHub API Docs](https://docs.github.com/en/rest?apiVersion=2022-11-28)
  - [Getting Started](https://docs.github.com/en/rest/using-the-rest-api/getting-started-with-the-rest-api?apiVersion=2022-11-28)

- **Git Attributes** `(layout)`
  - Git attributes are settings stored in the .gitattributes file, controlling how Git handles files in your repository. They can influence filtering (e.g., ignoring specific files),…
  - [Customizing Git - Git Attributes](https://git-scm.com/book/en/v2/Customizing-Git-Git-Attributes)
  - [gitattributes/gitattributes](https://github.com/gitattributes/gitattributes)
  - [The benefits of git attributes and how to set them up](https://medium.com/@cloudwala/the-benefits-of-git-attributes-and-how-to-set-them-up-87f90251b8e0)
- **Git LFS** `(layout)`
  - Git Large File Storage (LFS) is an extension that helps manage large files by tracking metadata, not storing entire files. It allows storing and tracking binary assets like images…
  - [Learning About Git Large File System (LFS)](https://medium.com/swlh/learning-about-git-large-file-system-lfs-72e0c86cfbaf)
  - [Git LFS (Large File Storage) | Learn Git](https://www.youtube.com/watch?v=jXsvFfksvd0)
- **REST API** `(layout)`
  - The GitHub REST API is a set of APIs that provide access to various GitHub features, such as user data, repository information, and commit history. It allows developers to interac…
  - [GitHub REST API documentation](https://docs.github.com/en/rest?apiVersion=2022-11-28)
  - [Quickstart for GitHub REST API](https://docs.github.com/en/rest/quickstart?apiVersion=2022-11-28)
  - [\[Tutorial\] - How to use GitHub REST API for Beginners](https://www.youtube.com/watch?v=OvfLavRD1Os)
- **GraphQL API**
  - The GitHub GraphQL API is a set of APIs that provides access to various GitHub features, such as user data, repository information, and commit history. It allows developers to int…
  - [Visit the Dedicated GraphQL Roadmap](https://roadmap.sh/graphql)
  - [GitHub GraphQL API documentation](https://docs.github.com/en/graphql)
  - [Forming calls with GraphQL](https://docs.github.com/en/graphql/guides/forming-calls-with-graphql)

## 23. Creating Apps

GitHub Apps are a way to integrate with the GitHub platform programmatically, using either the REST API or GraphQL API. They allow developers to create custom integrations that can automate tasks, provide real-time notifications, and build custom workflows.

  - [Creating GitHub Apps](https://docs.github.com/en/apps/creating-github-apps)

- **GitHub Apps** `(layout)`
  - A GitHub App is a way to integrate with the GitHub platform programmatically, using either the REST API or GraphQL API. It allows developers to create custom integrations that can…
  - [GitHub Apps Documentation](https://docs.github.com/en/apps)
- **OAuth Apps**
  - GitHub OAuth Apps allow developers to integrate with GitHub using OAuth 2.0 authentication. They enable secure, token-based access to specific GitHub resources like repositories,…
  - [Creating an OAuth app](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/creating-an-oauth-app)
  - [GitHub Login With React (GitHub APIs, GitHub OAuth 2.0 Authentication)](https://www.youtube.com/watch?v=rRn2EisxPl4)

## 24. Webhooks

GitHub Webhooks allow developers to receive real-time notifications about events happening within their repository, such as commits, pull requests, and issues. These webhooks enable users to automate tasks, integrate with other services, and build custom work…

  - [About webhooks](https://docs.github.com/en/webhooks/about-webhooks)
  - [Webhooks documentation](https://docs.github.com/en/webhooks)
  - [How to use GitHub Webhooks with Discord](https://www.youtube.com/watch?v=-gyEHj0CVx0&)

- **Secrets and Env Vars** `(layout)`
  - Secrets store sensitive values like API keys or passwords securely, configured in a repository's settings and referenced in workflows without exposing their actual values in logs.…
  - [Using secrets in GitHub Actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions)
  - [Store information in variables](https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/store-information-in-variables)
  - [CI/CD Secret Exposure: Hands-on Exercise](https://ransomleak.com/exercises/cicd-secret-exposure/)
  - +1 more
- **Caching Dependencies** `(layout)`
  - Caching dependencies in GitHub Actions stores files like package manager directories between workflow runs, avoiding the need to reinstall them from scratch every time. The `actio…
  - [Caching dependencies to speed up workflows](https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/caching-dependencies-to-speed-up-workflows)
  - [Cache Management with GitHub actions](https://www.youtube.com/watch?v=7PVUjRXUY0o)
- **Storing Artifacts** `(layout)`
  - Artifacts are files produced during a workflow run, like build outputs or test reports, that can be saved and downloaded after the workflow finishes. The `actions/upload-artifact`…
  - [Storing and sharing data from a workflow](https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/storing-and-sharing-data-from-a-workflow)
- **Workflow Status** `(layout)`
  - Workflow status indicates whether a GitHub Actions run succeeded, failed, or is still in progress, shown directly on commits, pull requests, and the Actions tab. Status checks can…
  - [Adding a workflow status badge to your repository](https://docs.github.com/en/actions/monitoring-and-troubleshooting-workflows/monitoring-workflows/adding-a-workflow-status-badge)
- **Marketplace Actions** `(layout)`
  - Marketplace Actions are pre-built, reusable workflow steps published by GitHub and the community that can be added to any workflow. Instead of writing custom scripts for common ta…
  - [GitHub MarketPlace - Actions](https://github.com/marketplace?type=actions)
- **Deploying Static Websites** `(layout)`
  - Deploying static websites on GitHub Pages involves uploading and serving website content that is generated beforehand, without dynamic functionality. This approach allows for fast…
  - [How to Host a Website on GitHub Pages Free (Custom Domain Setup Included)](https://www.youtube.com/watch?v=e5AwNU3Y2es)

## 25. GitHub Copilot

GitHub Copilot is an AI-powered code-completion tool that helps developers write code faster and with less errors. It uses a combination of machine learning algorithms and access to GitHub's vast repository of open-source code to provide context-aware suggest…

  - [Quickstart for GitHub Copilot](https://docs.github.com/en/copilot/quickstart)
  - [Intro to GitHob Copilot in Visual Studio](https://www.youtube.com/watch?v=z1ycDvspv8U)
  - [GitHub Copilot in VSCode: Top 10 Features Explained](https://www.youtube.com/watch?v=2nPoiUJpDaU)

*No subtopics.*

## 26. GitHub Gists

A GitHub Gist is a small code or text snippet that can be shared with others. It is a simple way to share code, configuration files, or other snippets of text without creating a full-fledged repository. Gists are useful for sharing examples, demos, or tutoria…

  - [Creating Gists](https://docs.github.com/en/get-started/writing-on-github/editing-and-sharing-content-with-gists/creating-gists)
  - [REST API endpoints for Gists](https://docs.github.com/en/rest/gists/gists?apiVersion=2022-11-28)

*No subtopics.*

## 27. GitHub Models

GitHub Models is a feature that allows developers to search, explore, and use pre-trained AI models from various sources. This platform provides a way to discover and experiment with these models, making it easier to integrate AI capabilities into software pr…

  - [Prototyping with AI models](https://docs.github.com/en/github-models/prototyping-with-ai-models)
  - [GitHub Models DEMO | AI models for developers on GitHub](https://www.youtube.com/watch?v=WiBB8Lsgl7I)

*No subtopics.*

## 28. GitHub Packages

GitHub Packages is a package hosting service that lets developers publish and manage packages, like npm, Docker, or Maven artifacts, directly within GitHub. It integrates with existing repository permissions, so access to a package can follow the same rules a…

  - [Introduction to GitHub Packages](https://docs.github.com/en/packages/learn-github-packages/introduction-to-github-packages)
  - [GitHub Packages documentation](https://docs.github.com/en/packages)

*No subtopics.*

## 29. GitHub Pages

GitHub Pages is a feature that allows users to host and publish web content directly from their GitHub repositories. It provides a simple way to create and deploy websites, blogs, or projects without the need for manual configuration or maintenance. Users can…

  - [About GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages)
  - [Creating a GitHub Pages site](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site)
  - [GitHub Pages examples](https://github.com/collections/github-pages-examples)

- **Custom Domains** `(layout)`
  - On GitHub Pages, users can customize their site's URL by connecting a custom domain to their repository. This feature allows users to use their own domain name instead of the defa…
  - [Configuring a Custom Domain for Your GitHub Pages Site](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site)
  - [How to Host a Website on GitHub Pages Free (Custom Domain Setup Included)](https://www.youtube.com/watch?v=e5AwNU3Y2es&t=156s)
- **Static Site Generators** `(layout)`
  - GitHub offers a set of static site generators (SSGs) that allow users to create and deploy websites directly from their GitHub repositories. These SSGs include `Jekyll`, `Hugo`, a…
  - [Static Site Generators](https://github.com/collections/static-site-generators)
  - [About GitHub Pages and Jekyll](https://docs.github.com/en/pages/setting-up-a-github-pages-site-with-jekyll/about-github-pages-and-jekyll)

## 30. GitHub Marketplace

GitHub Marketplace is a platform that allows developers to discover, install, and manage third-party tools and services directly within their GitHub environment. These tools can provide a range of features, such as code analysis, project management, or collab…

  - [GitHub Marketplace](https://github.com/marketplace)
  - [About GitHub Marketplace for apps](https://docs.github.com/en/apps/github-marketplace/github-marketplace-overview/about-github-marketplace-for-apps)

*No subtopics.*

## 31. GitHub Codespaces

GitHub Codespaces provides a cloud-based development environment that can be launched directly from a repository, complete with a configured editor and terminal. It uses a configuration file, typically a `devcontainer.json`, to define the environment's tools,…

  - [GitHub Codespaces Overview](https://docs.github.com/en/codespaces/overview)
  - [How to Deploy a GitHub Codespace](https://www.youtube.com/watch?v=_01iCF9sO1c)

*No subtopics.*

## 32. GitHub Education

GitHub Education is a program that provides free and discounted access to GitHub's developer tools, services, and resources for students, teachers, and researchers. This program aims to support education and research in software development, by making it easi…

  - [official GitHub Education Docs](https://education.github.com/)
  - [GitHub GitHub Education: free programs, technology, and opportunities available for Students](https://www.youtube.com/watch?v=HIVFdN9VGgw)

- **Student Developer Pack**
  - The GitHub Student Developer Pack is a collection of developer tools and resources that are offered free or at a discounted price to students through the GitHub Education program.…
  - [Apply to GitHub Education as a student](https://docs.github.com/en/education/explore-the-benefits-of-teaching-and-learning-with-github-education/github-education-for-students/apply-to-github-education-as-a-student)
- **GitHub Classroom** `(layout)`
  - GitHub Classroom is an integrated feature within GitHub that allows educators to create and assign homework assignments, projects, or quizzes directly to students. This feature st…
  - [About GitHub Classroom](https://docs.github.com/en/education/manage-coursework-with-github-classroom/get-started-with-github-classroom/about-github-classroom)
  - [GitHub Classroom - Getting Started Guide](https://www.youtube.com/watch?v=xVVeqIDgCvM&list=PLIRjfNq867bewk3ZGV6Z7a16YDNRCpK3u)
- **Campus Program** `(layout)`
  - The GitHub Campus Program offers GitHub Enterprise Cloud and GitHub Enterprise Server free-of-charge for schools that want to make the most of GitHub for their community. This pro…
  - [About GitHub Campus Program](https://docs.github.com/en/education/explore-the-benefits-of-teaching-and-learning-with-github-education/use-github-at-your-educational-institution/about-github-campus-program)

## 33. GitHub Security

GitHub Security covers the built-in tools that help identify and fix vulnerabilities in a repository, such as dependency scanning, secret scanning, and code scanning. These features can flag outdated dependencies with known vulnerabilities or detect accidenta…

  - [GitHub security features](https://docs.github.com/en/code-security/getting-started/github-security-features)
  - [Dependabot Quick-start Guide](https://docs.github.com/en/code-security/getting-started/dependabot-quickstart-guide)
  - [About user alerts](https://docs.github.com/en/code-security/secret-scanning/managing-alerts-from-secret-scanning/about-alerts#about-user-alerts)
  - [Git and Repository Security: Hands-on Labs](https://ransomleak.com/catalogue/git-security/)

*No subtopics.*

## 34. GitHub Sponsors

GitHub Sponsors lets developers and organizations receive financial support directly from users who want to fund their open source work. Sponsors can choose a one-time or recurring monthly contribution, and maintainers can offer different sponsorship tiers wi…

  - [Sponsoring an open source contributor through GitHub](https://docs.github.com/en/sponsors/sponsoring-open-source-contributors/sponsoring-an-open-source-contributor-through-github)
  - [Receiving sponsorships through GitHub Sponsors](https://docs.github.com/en/sponsors/receiving-sponsorships-through-github-sponsors)

*No subtopics.*

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Repository Initialization

- **git init**
  - The `git init` command creates a new Git repository. It can be used to convert an existing, unversioned project to a Git repository or initialize a new, empty repository. Most oth…
- **git config**
  - `git config` sets configuration values that control how Git behaves, such as the user's name, email, and default editor. These settings can apply at different levels: system-wide,…
- **Local vs Global Config**
  - Git configuration can be set at the local level, which applies only to the current repository, or at the global level, which applies to every repository for that user. Local setti…
- **Working Directory**
  - The working directory is the actual folder on disk where a developer edits files. It reflects the current state of the project, including any changes that have not yet been staged…
- **Staging Area**
  - The staging area, also called the index, is where changes are prepared before being committed. Running `git add` moves specific changes from the working directory into the staging…

### Intro and Git Commands

- **Committing Changes**
  - Committing saves a snapshot of the staged changes to the repository's history, along with a message describing what was changed and why. Each commit gets a unique hash that identi…
- **.gitignore**
  - Ignored files are tracked in a special file named `.gitignore` that is checked in at the root of your repository. There is no explicit git ignore command: instead the `.gitignore`…
- **Viewing Commit History**
  - Viewing commit history shows the sequence of commits made to a repository, typically through the `git log` command. Each entry includes the commit hash, author, date, and message,…
- **Rebase**
  - Rebasing in Git is a powerful and potentially complex feature used to reorganize or modify a series of commits. The primary purpose of rebasing is to create a cleaner, more linear…
- **Forking vs Cloning**
  - Forking creates a personal copy of someone else's repository under the user's own GitHub account, allowing changes without affecting the original project. Cloning downloads a copy…

### Commenting

- **Issues**
  - Issues are used to track bugs, feature requests, or tasks related to a repository. Each issue has a title, description, and optional labels, assignees, and milestones, and it can…
- **Pull Requests**
  - A pull request is a proposal to merge a set of changes from one branch into another. In a pull request, collaborators can review and discuss the proposed set of changes before the…
- **Labelling Issues / PRs**
  - Labels are colored tags applied to issues and pull requests to categorize them by type, priority, or status. Common examples include "bug," "enhancement," or "help wanted," and re…
- **Saved Replies**
  - Saved replies let users store commonly used comment templates that can be inserted into issues or pull requests with a click. This is useful for repetitive responses, like closing…
- **Mentions**
  - Mentions on GitHub allow you to notify specific users or teams about comments, issues, pull requests, or other activities. This feature improves collaboration by encouraging parti…
- **Reactions**
  - Reactions in GitHub are a way for users to express their feelings or opinions about issues, pull requests, comments, and other discussions without adding additional comments. They…
- **GitHub Discussions**
  - GitHub Discussions is a forum-style feature for conversations that don't fit the structure of an issue, such as general questions, ideas, or announcements. Unlike issues, discussi…

### Creating PR

- **PR from a Fork**
  - A pull request from a fork lets a contributor propose changes to a repository they don't have write access to. The contributor forks the repository, makes changes on their own cop…
- **Collaborators**
  - Collaborators in GitHub are users who have been granted direct access to a repository by the repository owner or organization administrators. Collaborators can perform actions lik…

### Common Hooks

- **post-checkout**
  - Git post-checkout hooks are scripts that run automatically after a successful `git checkout` operation. These hooks provide a way to customize Git's behavior and perform specific…
- **post-update**
  - Git post-update hooks are scripts that run automatically after a successful push to a repository. These hooks are executed on the remote repository and are typically used for serv…
- **pre-commit**
  - The `pre-commit` hook runs before a commit is finalized, giving a chance to inspect the staged changes and abort the commit if something is wrong. It's frequently used to run lint…
- **pre-push**
  - The `pre-push` hook runs before commits are pushed to a remote repository, allowing checks to run on the commits about to be shared. It's often used to run a test suite or verify…

### Other side boxes

- **Scheduled Workflows**
  - Scheduled workflows run automatically at specified times using cron syntax under the `schedule` trigger in a workflow file. This is useful for recurring tasks like nightly builds,…
- **Workflow Runners**
  - Workflow runners are the environments where GitHub Actions workflows are executed. They are hosted on GitHub-hosted virtual machines (GHVMs) or self-hosted runners. Each runner ha…
- **Workflow Context**
  - Workflow context in GitHub Actions refers to the environment and variables that are available to a workflow. It includes information about the workflow's execution, such as the ev…
