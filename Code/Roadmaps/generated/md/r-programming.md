# R Programming

**Track:** `r-programming`
**Type:** skill
**Source stats:** 129 content boxes, 59 content edges, 13 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. What is R

R is a programming language built for statistical computing and data analysis. Bell Labs statisticians created its predecessor, S, in the 1970s, and R emerged in the 1990s as an open-source implementation of similar ideas. It comes with built-in support for v…

  - [Introduction to R](https://www.r-project.org/about.html)
  - [R Introduction](https://www.w3schools.com/r/r_intro.asp)
  - [What Is R Programming? Definition, Use Cases and FAQ](https://www.coursera.org/articles/what-is-r-programming)
  - [R programming for ABSOLUTE beginners](https://www.youtube.com/watch?v=FY8BISK5DpM)

- **R vs Python for Data Work**
  - R and Python solve overlapping problems but come from different roots. R grew out of statistics departments, so its core language and packages treat data frames, vectors, and stat…
  - [Visit the Dedicated Python For Data Analysis Roadmap](https://roadmap.sh/python-data-analysis)
  - [Python vs. R: What’s the Difference?](https://www.ibm.com/think/topics/python-vs-r)
  - [Python or R for Data Analysis: Which Should You Learn?](https://www.coursera.org/articles/python-or-r-for-data-analysis)
  - +1 more
- **Installing R**
  - Installing R involves downloading the base software environment from the Comprehensive R Archive Network (CRAN) and executing the installer for your specific operating system. Thi…
  - [Installing R](https://intro2r.com/install_r.html)
  - [Installing R and RStudio](https://rstudio-education.github.io/hopr/starting.html)
  - [R Programming Tutorial - Learn the Basics of Statistical Computing](https://www.youtube.com/watch?v=_V8eKsto3Ug)
  - +1 more
- **Your First R Script**
  - A first R script is usually a short file with a few lines of code, like assigning a variable and printing it, run to confirm your R installation actually works. Writing and runnin…
  - [Using R for the very first time?](https://towardsdatascience.com/using-r-for-the-very-first-time-7d78c526ae68/)
  - [R Programming Tutorial - Learn the Basics of Statistical Computing](https://www.youtube.com/watch?v=_V8eKsto3Ug)

## 2. Setting Up

Setting up R involves configuring the tools around the language itself: managing packages, choosing an IDE, and preparing ways to publish finished work. It's the practical groundwork that makes everyday R work smooth.

*No subtopics.*

## 3. Data Types

R organizes values into a handful of basic types: numbers, text, and logical values, among others. Every piece of data in R falls into one of these categories, and knowing them shapes how code is written and debugged.

  - [R Data Types](https://intro2r.com/data-types.html)
  - [Data types in R programming](https://www.youtube.com/watch?v=VtUVQWl0aRA)

- **Numeric**
  - Numeric is R's default type for numbers with decimal points, such as `3.14` or `2.0`, stored internally as double-precision floating point values. Almost all arithmetic in R produ…
  - [Numerics](https://www.w3schools.com/r/r_numbers.asp)
  - [Numeric Types](https://statsandr.com/blog/data-types-in-r/#numeric)
- **Character**
  - Character is R's type for text, written inside single or double quotes, like `"hello"`. R provides many built-in and package functions for searching, splitting, and reformatting t…
  - [Character](https://www.r-tutor.com/r-introduction/basic-data-types/character)
  - [R Strings](https://www.w3schools.com/r/r_strings.asp)
- **Matrices** `(layout)`
  - A matrix is a two-dimensional grid of values, all of the same type, arranged in rows and columns. Matrices support standard linear algebra operations like multiplication, transpos…
  - [R Matrices](https://www.w3schools.com/r/r_matrices.asp)
  - [Understanding Matrices in R Programming](https://www.r-bloggers.com/2023/11/understanding-matrices-in-r-programming/)
  - [Matrices in R](https://www.youtube.com/watch?v=3fHRSAYgRKY)
  - +1 more
- **Complex**
  - Complex numbers combine a real and imaginary part, written in R as something like `3+2i`. They come up in specialized mathematical work, such as signal processing, but most day-to…
  - [Complex Types](https://www.r-tutor.com/r-introduction/basic-data-types/complex)

## 4. Basic Syntax

Basic R syntax is the small set of building blocks used to write any R code: variables, operators, comments, and simple control structures. Getting comfortable with these is necessary before anything more complex makes sense.

  - [R for Data Science (2e)](https://r4ds.hadley.nz/)
  - [Harvard CS50’s Intro to R Programming](https://www.youtube.com/watch?v=g_3IKHG-rfA)
  - [Learn R in 39 minutes](https://www.youtube.com/watch?v=yZ0bV2Afkjc)
  - [R programming in one hour - a crash course for beginners](https://www.youtube.com/watch?v=eR-XRSKsuR4)

- **Creating Variables**
  - Creating a variable stores a value under a name so you can reuse it later, most commonly using the `<-` assignment operator, though `=` also works in most contexts. Once assigned,…
  - [R Variables](https://www.w3schools.com/r/r_variables.asp)
  - [Creating Variables in R](https://www.youtube.com/watch?v=FmK79_MgO-8)
- **Pipe**
  - The pipe operator takes the result on its left and passes it as the first argument to the function on its right, letting you chain several operations in a readable, top-to-bottom…
  - [R Pipe Operator: %\>% vs |\>, The Complete Guide to Both Pipes](https://r-statistics.co/R-Pipe-Operator.html)
  - [Finally Explained: The Difference Between R's Pipe Operators](https://www.youtube.com/watch?v=uIL9gMjn40Y)
  - [Introducing the Pipe Operator in R](https://www.youtube.com/watch?v=Stt3qEuIeso)
- **Comments**
  - Comments start with `#` and are ignored when R runs the code, letting you leave notes explaining what a piece of code does or why. They don't affect how a script executes, but the…
  - [R Comments](https://www.w3schools.com/r/r_comments.asp)
  - [how to add comments in your R codes](https://www.youtube.com/watch?v=1ELURZg8IIY)
- **Conditional Statements**
  - Conditional statements let code branch based on whether something is true or false, using `if`, `else if`, and `else`. R evaluates the condition, runs the matching block, and skip…
  - [Conditional statements](https://intro2r.com/conditional-statements.html)
  - [R If ... Else](https://www.w3schools.com/r/r_if_else.asp)
  - [Conditional Statements in R (If, Else If, and Else)](https://www.youtube.com/watch?v=YT6OXoTIjOk)
- **Loops**
  - A `for` loop repeats a block of code once for each element in a vector or list. A `while` loop repeats as long as a condition stays true, useful when you don't know in advance how…
  - [R Loops](https://intro2r.com/loops.html)
  - [Loops](https://rstudio-education.github.io/hopr/loops.html)
  - [Loops using R programming](https://www.youtube.com/watch?v=UvopClD98LQ)

## 5. Type Conversion

Type conversion is deliberately changing a value from one type to another, such as turning the character `"5"` into the numeric value `5` with `as.numeric()`. R also does this automatically in some situations, called coercion, which can cause quiet bugs when…

  - [Data Type Conversion in R](https://www.youtube.com/watch?v=_rPde-SPDVE)
  - [Data Types in R Programming and Data type conversion](https://medium.com/swlh/data-types-in-r-programming-and-data-type-conversion-1bb613213708)

*No subtopics.*

## 6. Data Structures

R holds data in a small set of structures: vectors, lists, and various tabular formats like data frames. Nearly everything done in R involves working with one of these.

  - [R Data Structures](https://www.w3schools.com/r/r_data_structures.asp)
  - [Basic Data Structures in R: Vectors, Matrices, and Data Frames](https://www.r-bloggers.com/2025/01/basic-data-structures-in-r-vectors-matrices-and-data-frames/)
  - [BASIC DATA STRUCTURES IN R PROGRAMMING](https://www.youtube.com/watch?v=k0zLwDAQ6Uw)

- **Lists**
  - A list is a flexible container that can hold elements of different types and lengths in a single object, unlike a vector, which requires uniform type. A single list might hold a c…
  - [R Lists](https://www.w3schools.com/r/r_lists.asp)
  - [Working with lists in R](https://www.youtube.com/watch?v=X8lNTDeiKiE)
- **Arrays**
  - An array generalizes a matrix to more than two dimensions, storing values of a single type across any number of dimensions you specify. Arrays are less common in everyday data ana…
  - [R Arrays](https://www.w3schools.com/r/r_arrays.asp)
  - [R Basics 11 - Arrays](https://www.youtube.com/watch?v=oYhP2WZYpBY)
- **Factors**
  - A factor represents categorical data, storing a fixed set of possible values called levels, such as "low", "medium", "high". Internally, R stores factors as integers mapped to tho…
  - [R Factors](https://www.w3schools.com/r/r_factors.asp)
  - [Factors](https://r4ds.had.co.nz/factors.html)
  - [Factor Variables in R](https://www.youtube.com/watch?v=cspQYQLZbCo)
- **Data Frames**
  - A data frame is R's standard structure for tabular data, organized into rows and columns where each column can hold a different type but all values within a column share the same…
  - [R Data Frames](https://www.w3schools.com/r/r_data_frames.asp)
  - [R Tutorial - Using the Data Frame in R](https://www.youtube.com/watch?v=9f2g7RN5N0I)
- **Data Tables**
  - A data table is the structure provided by the data.table package, built specifically for fast, memory-efficient operations on large datasets. It extends the data frame with a more…
  - [Introduction to data.table](https://cran.r-project.org/web/packages/data.table/vignettes/datatable-intro.html)
  - [DT: An R interface to the DataTables library](https://rstudio.github.io/DT/)
  - [data.table Package in R](https://www.youtube.com/playlist?list=PLu6UwBFCnlEcb47DE-yWPjoEeZp10PDJz)

## 7. Functions

A function packages a piece of logic under a name so it can be reused without repeating code. Writing and using functions well, including how they accept inputs and return values, is central to structuring any real R project.

  - [R Functions](https://www.w3schools.com/r/r_functions.asp)
  - [Functions](https://r4ds.had.co.nz/functions.html)
  - [A tutorial for writing functions in R](https://www.youtube.com/watch?v=3uK1OzA7CTs)
  - [Create functions in R](https://www.youtube.com/watch?v=dCyj1MCOMrw)

- **Arguments & Defaults**
  - Function arguments are the inputs a function accepts, and default values let you specify what an argument should be if the caller doesn't provide one. Writing `function(x, na.rm =…
  - [R Functions](https://adv-r.hadley.nz/functions.html)
  - [Create functions in R](https://www.youtube.com/watch?v=dCyj1MCOMrw)
- **Scopes**
  - Scoping determines which variables a function can see and use while it runs. R uses lexical scoping, meaning a function looks first inside itself, then in the environment where it…
  - [Scoping Rules of R](https://bookdown.org/rdpeng/rprogdatascience/scoping-rules-of-r.html)
  - [Lexical scoping](https://adv-r.hadley.nz/functions.html)
  - [R Scoping Rules](https://www.youtube.com/watch?v=Xom1XXqiwV0)
- **Apply Family**
  - The apply family is a set of base R functions that apply another function to every element of a vector, list, or data structure, replacing many uses of explicit loops. `lapply()`…
  - [apply family in r apply(), lapply(), sapply(), mapply() and tapply()](https://www.r-bloggers.com/2021/05/apply-family-in-r-apply-lapply-sapply-mapply-and-tapply/)
  - [apply, lapply, sapply in R: The apply Family Explained](https://coddy.tech/docs/r/apply-family)
  - [Apply Functions in R](https://www.youtube.com/watch?v=i8xYAX5dH-o)

## 8. Error Handling

Error handling is the practice of catching and responding to problems in code instead of letting them crash a script outright. `tryCatch()` lets code that might fail specify what should happen if it does, such as logging a message or returning a default value…

  - [Catch Me If You Can: Exception Handling in R](https://www.r-bloggers.com/2023/11/catch-me-if-you-can-exception-handling-in-r/)
  - [Error Handling and Generation](https://bookdown.org/rdpeng/RProgDA/error-handling-and-generation.html)
  - [R Tutorial Playlist - Error handler, try catch statement](https://www.youtube.com/watch?v=ShGJy5beTJo)

- **Debugging**
  - Debugging means finding out why code isn't behaving as expected, using tools like `browser()`, which pauses execution at a specific line so you can inspect variables, and `traceba…
  - [Debugging](https://adv-r.hadley.nz/debugging.html)
  - [Debugging with the RStudio IDE](https://support.posit.co/hc/en-us/articles/205612627-Debugging-with-the-RStudio-IDE)
  - [Introduction to the RStudio Debugger](https://www.youtube.com/watch?v=QQxTf3o07NU)
- **tidyverse** `(layout)`
  - The tidyverse is a collection of R packages designed to work together around a shared philosophy and consistent syntax for data science tasks. It includes packages for data manipu…
  - [tidyverse](https://tidyverse.org/)
  - [tidyverse](https://github.com/tidyverse)
  - [R Tidyverse Tutorial](https://www.youtube.com/playlist?list=PLLxj8fULvXwGOf8uHlL4Tr62oXSB5k_in)
  - +1 more

## 9. Importing Data

Importing data means getting information from outside sources into R, whatever form it originally takes. Flat files, spreadsheets, web pages, and APIs each need a different approach to load correctly.

  - [Importing Data](https://intro2r.com/importing-data.html)
  - [Importing Data Files into R](https://libguides.chapman.edu/R/import)
  - [How to import data and install packages.](https://www.youtube.com/watch?v=e8B9YU_M5FM)

- **Excel**
  - Excel files store data in a binary or XML-based format that differs from plain text files, often including multiple sheets and formatting within a single file. R doesn't read them…
  - [Read Excel Files in R: readxl & openxlsx](https://www.datanovia.com/learn/programming/importing-exporting-data/read-excel-files-in-r)
  - [Reading and Importing Excel Files Into R With readxl](https://www.youtube.com/watch?v=YxPpNe1UufU)
  - [How to import data from Excel files to R | R Programming](https://www.youtube.com/watch?v=q66Gk-DPBh4)
- **JSON**
  - JSON is a structured text format built around nested key-value pairs, commonly returned by web APIs. Parsing it in R usually means using a package like jsonlite to convert the res…
  - [Processing JSON data](https://datacarpentry.github.io/r-socialsci/07-json.html)
  - [How to read JSON files in R](https://www.educative.io/answers/how-to-read-json-files-in-r)
  - [Read JSON Data into R](https://www.youtube.com/watch?v=ngALTXed0F0)
- **Web Scraping**
  - Web scraping extracts data directly from a website's HTML when that data isn't offered through a proper API or downloadable file. The rvest package reads a webpage's HTML and lets…
  - [Web scraping in R](https://statsandr.com/blog/web-scraping-in-r/)
  - [Web scraping tutorial](https://r4ds.hadley.nz/webscraping.html)
  - [Web Scrape Text from ANY Website](https://www.youtube.com/watch?v=v8Yh_4oE-Fs)
  - +1 more
- **stringr** `(layout)`
  - stringr provides a consistent, well-documented set of functions for working with text, covering tasks like detecting patterns, extracting substrings, and combining strings. Every…
  - [Introduction to stringr](https://stringr.tidyverse.org/articles/stringr.html)
  - [String Manipulation with Stringr](https://www.r-bloggers.com/2021/02/string-manipulation-with-stringr/)
  - [R Split Data Frame Variable into Multiple Columns](https://www.youtube.com/watch?v=xrrWLKRfZWY&list=PLu6UwBFCnlEcz07b8igt-KbXieC1ZsgCB)
- **forcats** `(layout)`
  - forcats provides tools for working with factors, R's data type for categorical variables, making common tasks like reordering levels or lumping rare categories together more strai…
  - [Introduction to forcats](https://forcats.tidyverse.org/articles/forcats.html)
  - [Using the forcats package to manipulate factor variables.](https://www.youtube.com/watch?v=AClIvVfqspY)
  - [Working with factors and categorical variables](https://www.youtube.com/watch?v=26US5GD_6-s)

## 10. Data Cleaning

Data cleaning means fixing messy, inconsistent, or incomplete data before it's ready for analysis. It includes converting types, cleaning text, handling missing values, and detecting outliers.

  - [Cleaning data and core functions](https://epirhandbook.com/en/new_pages/cleaning.html)
  - [Learn R: Data Cleaning Cheatsheet](https://www.codecademy.com/learn/learn-r/modules/learn-r-data-cleaning/cheatsheet)
  - [Best Practices for Data Cleaning and Preprocessing](https://www.r-bloggers.com/2023/08/best-practices-for-data-cleaning-and-preprocessing/)
  - [Data Cleaning With R](https://www.youtube.com/playlist?list=PLBnFxG6owe1HeSD3ICbWuciHXw6VkkpC4)

- **Group By & Summarize** `(layout)`
  - Grouping splits a data frame into groups based on one or more columns, and summarizing then collapses each group down to a single summary row, such as a group's average or count.…
  - [Summarise each group down to one row](https://dplyr.tidyverse.org/reference/summarise.html)
  - [How to Group and Summarize Data in R](https://www.r-bloggers.com/2022/06/how-to-group-and-summarize-data-in-r/)
  - [Group by and Summarise functions in R programming](https://www.youtube.com/watch?v=XoApM8QrPl8)

## 11. Strings and Dates

Text and date or time values are two of the most common sources of messy, inconsistently formatted data in real datasets. Getting comfortable handling both pays off across nearly every other part of analysis.

  - [Strings in R](https://r4ds.had.co.nz/strings.html)
  - [A Comprehensive Introduction to Handling Date & Time in R](https://www.r-bloggers.com/2020/04/a-comprehensive-introduction-to-handling-date-time-in-r/)
  - [String Manipulation with stringr](https://www.youtube.com/watch?v=QKKyV2FpFLA&t=325s)
  - [Difference Between Dates in R](https://www.youtube.com/watch?v=rH8l2FOGUbM)

- **String Manipulation**
  - String manipulation covers searching, extracting, replacing, and combining text values, most commonly using the stringr package's consistent `str_` functions. Text data shows up c…
  - [Strings Tutorial](https://r4ds.had.co.nz/strings.html)
  - [String Manipulation with stringr](https://www.youtube.com/watch?v=QKKyV2FpFLA)
- **Regular Expressions**
  - Regular expressions are a pattern-matching language for describing sequences of characters, used to search, validate, or extract specific pieces of text. A pattern like `^\d{3}-\d…
  - [Regular expressions in R](https://r4ds.hadley.nz/regexps.html)
  - [Regular expressions](https://stringr.tidyverse.org/articles/regular-expressions.html)
  - [Finally Understand Regular Expressions](https://www.youtube.com/watch?v=IzBk58Eorr4)
  - +1 more
- **R Dates & Times**
  - Base R represents dates and times using specific classes: `Date` for calendar dates and `POSIXct` for date-times that include a time component. These classes let you do arithmetic…
  - [Dates and times](https://r4ds.hadley.nz/datetimes.html)
  - [A Comprehensive Introduction to Handling Date & Time in R](https://www.r-bloggers.com/2020/04/a-comprehensive-introduction-to-handling-date-time-in-r/)
  - [Working with dates](https://epirhandbook.com/en/new_pages/dates.html)
  - +1 more

## 12. Data Manipulation

Manipulating data means filtering, grouping, joining, and reshaping it once it's already loaded into R. Most of the real work in an analysis happens here, between importing raw data and producing final results.

- **Reshaping** `(layout)`
  - Reshaping changes the layout of a dataset without changing its underlying content, most commonly converting between wide and long formats. Wide format spreads related values acros…
  - [Data Reshaping in R Tutorial](https://www.datacamp.com/tutorial/data-reshaping-in-r)
  - [R Data Reshaping](https://data-flair.training/blogs/r-data-reshaping-function-package/)
  - [Reshaping the Data in R](https://www.youtube.com/watch?v=Dc5MtA3Yej0)
- **Map Functions** `(layout)`
  - Map functions apply a function to every element of a list or vector and collect the results, avoiding the need for an explicit loop. purrr's `map()` always returns a list, while v…
  - [Mastering the map() Function in R: A Comprehensive Guide](https://www.r-bloggers.com/2024/03/mastering-the-map-function-in-r-a-comprehensive-guide/)
  - [Functionals in R](https://adv-r.hadley.nz/functionals.html)
  - [Alternative to for loops in R with purrr's map, map_dbl, and map_dfr functions (CC043)](https://www.youtube.com/watch?v=nXQDiCTLTgU)

## 13. Exploratory Data Analysis

Exploratory data analysis is the first, applied pass at understanding a new dataset: summarizing it numerically and visually before any deeper modeling. It usually comes right after cleaning and right before more formal statistical analysis.

  - [Exploratory Data Analysis](https://r4ds.had.co.nz/exploratory-data-analysis.html)
  - [Exploratory Data Analysis in R: A Practical Workflow](https://www.datanovia.com/blog/exploratory-data-analysis-in-r)
  - [Exploratory Data Analysis in R: Towards Data Understanding](https://www.youtube.com/watch?v=JW5Ug6NQexg)

- **Summary Statistics**
  - Summary statistics condense a column of data down to a few representative numbers, like the mean, median, and standard deviation. They form the foundation for almost every deeper…
  - [Descriptive statistics in R](https://statsandr.com/blog/descriptive-statistics-in-r/)
  - [Understanding R’s describe() Function: A Complete Guide to Summary Statistics](https://www.r-bloggers.com/2026/04/understanding-rs-describe-function-a-complete-guide-to-summary-statistics/)
  - [Basic summary statistics in R](https://www.youtube.com/watch?v=MtiGnSZGSQs)
- **Distribution Analysis** `(layout)`
  - Distribution analysis looks at how values in a dataset are spread across their range, most commonly using histograms and boxplots. A histogram groups values into bins and shows ho…
  - [Exploring Data Distribution in R: A Comprehensive Guide](https://www.r-bloggers.com/2023/08/exploring-data-distribution-in-r-a-comprehensive-guide/)
  - [Visualizing Statistical Distributions in R](https://www.youtube.com/watch?v=qG7hByQnzuY)
- **Relationship Analysis**
  - Relationship analysis examines how two or more variables relate to each other, using tools like scatterplots for two numeric variables, correlation matrices for many numeric varia…
  - [Correlation coefficient and correlation test in R](https://statsandr.com/blog/correlation-coefficient-and-correlation-test-in-r/)
  - [Correlation and Regression Analysis in R](https://bookdown.org/siju_swamy/Stat_Lab/correlation-and-regression-analysis-in-r.html)
  - [Correlation Analysis in R](https://www.youtube.com/watch?v=1Yyp8nbMX1k)
  - +1 more

## 14. Base R Plotting

Base R includes plotting functions like `plot()`, `hist()`, and `boxplot()` that don't require any additional package. They're quick to use for a fast look at data and require no setup. Base R plots are generally less polished and more manual to customize tha…

  - [Simple base R plots](https://intro2r.com/simple-base-r-plots.html)
  - [R Plotting](https://www.w3schools.com/r/r_graph_plot.asp)
  - [Introduction to R: Plotting in Base R](https://www.youtube.com/watch?v=8HD4riFaqYs)

*No subtopics.*

## 15. ggplot2

ggplot2 is a data visualization package that follows the grammar of graphics, a system for describing and building graphs by combining independent components. It allows users to create complex plots by layering elements such as data, coordinate systems, and v…

  - [Introduction to ggplot2](https://ggplot2.tidyverse.org/articles/ggplot2.html)
  - [ggplot Tutorials](https://www.youtube.com/playlist?list=PLBnFxG6owe1HRvUL6A5QNF_8ujP8NdLMc)
  - [An introduction to data visualization using R programming](https://www.youtube.com/watch?v=HPJn1CMvtmI)

- **Common Plots**
  - Common plot types include line plots for trends over time, bar plots for comparing quantities across categories, histograms for showing the distribution of a single numeric variab…
  - [Top 50 ggplot2 Visualizations - The Master List (With Full R Code)](https://r-statistics.co/Top50-Ggplot2-Visualizations-MasterList-R-Code.html)
  - [ggplot2 R Galery](https://r-graph-gallery.com/ggplot2-package.html)
- **Grammar of Graphics**
  - The grammar of graphics is the conceptual framework ggplot2 is built on, describing any plot as a combination of data, a coordinate system, and layered geometric elements mapped t…
  - [The Grammar of Graphics](https://bookdown.org/gavinmasterson/dvfc/the-grammar-of-graphics.html)
  - [Grammar of Graphics](https://ramnathv.github.io/pycon2014-r/visualize/ggplot2.html)
  - [A Grammar of Graphics](https://www.youtube.com/watch?v=RCaFBJWXfZc)
- **Aesthetic Mappings**
  - Aesthetic mappings connect columns in your data to visual properties of a plot, like position, color, size, or shape. Writing `aes(x = year, y = revenue, color = region)` tells gg…
  - [Construct aesthetic mappings](https://ggplot2.tidyverse.org/reference/aes.html)
  - [Aesthetic Mappings](https://data-vis-using-r.info/10_aesthetics/aesthetics.html)
  - [Data Visualization with R: Aesthetic Mappings](https://www.youtube.com/watch?v=Kz-NDwt1plU)
- **Overplotting Techniques**
  - Overplotting happens when too many data points overlap on a plot, making it hard to see the true density or pattern, especially common with large datasets. Jittering adds small ra…
  - [Dealing with overplotting](https://bookdown.dongzhuoer.com/hadley/ggplot2-book/overplotting)
  - [Overplotting - Data Analysis with R](https://www.youtube.com/watch?v=DlDQLxYRB4w)
- **Faceting & Themes**
  - Faceting splits a single plot into a grid of smaller plots, one for each level of a categorical variable, making it easy to compare patterns across groups side by side. Themes con…
  - [Lay out panels in a grid](https://ggplot2.tidyverse.org/reference/facet_grid.html)
  - [Faceting](https://ggplot2-book.org/facet.html)
  - [Complete themes](https://ggplot2.tidyverse.org/reference/ggtheme.html)
  - +1 more
- **Best Practices**
  - Good data visualization practice means choosing chart types and design choices that communicate data accurately rather than misleadingly. Common anti-patterns include truncated ax…
  - [ggplot tips](https://www.epirhandbook.com/en/new_pages/ggplot_tips.html)
  - [Simple Tricks to Improve ggplot Figures](https://medium.com/@sophiekearney/simple-tricks-to-improve-ggplot-figures-010202415824)
  - [Good Data Visualizations Don't Take Much Time | A ggplot2 Tutorial](https://www.youtube.com/watch?v=U8CrTL2kIDA)

## 16. Dashboards

Dashboards present data and analysis interactively, typically through a web page with charts, filters, and controls a viewer can adjust themselves. They're built either through general business intelligence tools or R-native frameworks, depending on the audie…

  - [Dashboards con R Markdown](https://epirhandbook.com/es/new_pages/flexdashboard.es.html)

- **Power BI / Tableau**
  - Power BI and Tableau are business intelligence tools for building dashboards, connecting to data sources and creating interactive visualizations largely through a visual interface…
  - [Connecting Tableau](https://help.tableau.com/current/pro/desktop/en-us/r_connection_manage.htm)
  - [Create Power BI visuals using R](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-r-visuals)
  - [Intro to R with Power BI](https://www.youtube.com/watch?v=NomSliJK3s4)
  - +1 more
- **Shiny**
  - Shiny is a framework for building interactive web applications directly in R, without needing to know HTML, CSS, or JavaScript. An app has two main parts: a UI defining what the u…
  - [Welcome to Shiny](https://shiny.posit.co/r/getstarted/shiny-basics/lesson1/)
  - [shiny](https://github.com/rstudio/shiny)
  - [Your first Shiny app](https://mastering-shiny.org/basic-app.html)
  - +1 more

## 17. Interactive Plots

Interactive plots let viewers hover over points for details, zoom into a region, or toggle categories on and off, rather than viewing a fixed, static image. They work particularly well in dashboards, reports viewed in a browser, or any context where the audie…

  - [https://medium.com/codetodeploy/data-visualization-with-r-creating-interactive-dashboards-1a7f0634346d](https://medium.com/codetodeploy/data-visualization-with-r-creating-interactive-dashboards-1a7f0634346d)

- **plotly**
  - plotly creates interactive charts that let viewers hover, zoom, and filter directly in the browser. It can convert many existing ggplot2 plots into interactive versions with a sin…
  - [Getting Started](https://plotly.com/r/getting-started/)
  - [Getting Started with Plotly in ggplot2](https://plotly.com/ggplot2/getting-started/)
  - [plotly.R](https://github.com/plotly/plotly.R)
  - +1 more

## 18. Statistical Analysis

Statistical analysis uses classical techniques to summarize data, test hypotheses, and model relationships between variables. It forms the theoretical and methodological core underneath a lot of applied data work.

  - [A Beginner's Guide to Statistical Analysis using RStudio](https://dev.to/up_min_sparcs/statistical-analysis-using-rstudio-3h7c)
  - [Statistics and Statistics with R Tutorials (All Videos) | MarinStatsLectures](https://www.youtube.com/playlist?list=PLqzoL9-eJTNBDdKgJgJzaQcY6OXmsXAHU)
  - [R programming for beginners – statistic with R](https://www.youtube.com/watch?v=ANMuuq502rE)

- **stats**
  - stats is the base R package that ships with every R installation, providing core statistical functions like `lm()` for regression, `t.test()` for hypothesis testing, and functions…
  - [stats Docs](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/00Index.html)
  - [stats Guide](https://r-universe.dev/manuals/stats.html)
- **rstatix** `(layout)`
  - rstatix provides a tidyverse-friendly interface for common statistical tests, wrapping base R functions like `t.test()` and `aov()` in a syntax that fits naturally into a dplyr pi…
  - [rstatix guide](https://kassambara.r-universe.dev/rstatix)
- **Correlation** `(layout)`
  - Correlation measures the strength and direction of a linear relationship between two numeric variables, expressed as a single number between negative one and positive one. A value…
  - [Correlation and Regression Analysis in R](https://bookdown.org/siju_swamy/Stat_Lab/correlation-and-regression-analysis-in-r.html)
  - [Correlation coefficient and correlation test in R](https://statsandr.com/blog/correlation-coefficient-and-correlation-test-in-r/)
  - [Correlation in R](https://www.youtube.com/watch?v=2yLpEeO0QNc)
- **Linear Regression** `(layout)`
  - Linear regression models the relationship between a numeric outcome and one or more predictor variables, fitting a straight line, or hyperplane with multiple predictors, that best…
  - [Linear regression in R](https://developer.ibm.com/tutorials/awb-linear-regression-in-r/)
  - [How to Do Linear Regression in R](https://www.datacamp.com/tutorial/linear-regression-R)
  - [Linear regression using R programming](https://www.youtube.com/watch?v=-mGXnm0fHtI)

## 19. Machine Learning

Machine learning builds predictive and pattern-finding models from data, using R's modern modeling frameworks. It builds directly on the statistical foundations covered earlier in the roadmap.

  - [An Introduction to Machine Learning with R](https://lgatto.github.io/IntroMachineLearningWithR/an-introduction-to-machine-learning-with-r.html)
  - [Machine learning with R](https://www.youtube.com/playlist?list=PLKBUk9FL4nBaHaW7C4_SAQfY_Wf-hupUG)

- **tidymodels**
  - tidymodels is a collection of R packages for building and evaluating machine learning models, designed to follow tidyverse conventions and work well with the pipe operator. It spl…
  - [Tidy Modeling with R](https://www.tmwr.org/)
  - [Getting Started](https://www.tidymodels.org/start/)
  - [TIDYMODELS](https://www.youtube.com/playlist?list=PLdYLMZa8u9JN8BXKGOCtT7v3CLxT8gmsh)
- **Logistic Regression** `(layout)`
  - Logistic regression models a binary outcome, like whether an event happens or not, as a function of one or more predictor variables. It predicts the probability of the outcome fal…
  - [Logistic Regression with R](https://bookdown.org/nhanhocumc/biodata-r/logisticr.html)
  - [Logistic Regression in R Tutorial](https://www.datacamp.com/tutorial/logistic-regression-R)
  - [Logistic Regression using R programming](https://www.youtube.com/watch?v=kwLsOsSI9JM)

## 20. NLP

NLP, or natural language processing, covers techniques for analyzing and extracting meaning from text data, such as tokenizing, measuring sentiment, or discovering topics across a collection of documents. R has a mature set of packages for this kind of work,…

  - [Natural Language Processing with R](https://s-ai-f.github.io/Natural-Language-Processing/)
  - [A Guide to Natural Language Processing with R](https://www.r-bloggers.com/2024/01/a-guide-to-natural-language-processing-with-r/)
  - [NLP in R Course](https://www.youtube.com/playlist?list=PLGey__rsxvBXNOv0Yq9jWcgo_iBH_Z9U_)
  - [Text Mining In R](https://www.youtube.com/watch?v=m8r7WtZ0voQ)

- **tidytext**
  - tidytext applies tidyverse conventions to text analysis, representing tokenized text as a data frame with one row per word. This tidy structure lets you use familiar dplyr verbs t…
  - [Text Mining with R: A Tidy Approach](https://www.tidytextmining.com/)
  - [R - Tidy Text](https://www.youtube.com/playlist?list=PLnORDsS8KLUdmR-0XmsawmY4FKSIC4aqB)
- **quanteda** `(layout)`
  - quanteda is a faster, more powerful text analysis package built for working with large corpora of documents, offering more advanced features than tidytext for tasks like document-…
  - [quanteda: Quantitative Analysis of Textual Data](https://quanteda.io/)
  - [quanteda](https://github.com/quanteda/quanteda)
  - [Quanteda-1. Introduction to R-package Quanteda](https://www.youtube.com/watch?v=ypMODS_onn0)

## 21. Geospatial Analysis

Geospatial analysis works with data tied to specific locations on Earth, using specialized structures and tools for handling coordinates, boundaries, and spatial relationships. It covers both vector data, like points and polygons, and raster data, like satell…

  - [Introduction to geospatial data analysis in R](https://pmarchand1.github.io/atelier_rgeo/rgeo_workshop.html)
  - [An Introduction to Spatial Data Analysis and Visualisation in R](https://data.geods.ac.uk/dataset/an-introduction-to-spatial-data-analysis-and-visualisation-in-r)
  - [Geospatial Data in R](https://www.youtube.com/playlist?list=PLD8eCxFKntVHGCOTs6Cvo_EAp1Xh-yVoQ)

- **terra**
  - terra handles raster data in R, grids of values like satellite imagery or elevation data, and has replaced the older, now retired raster package. It provides functions for reading…
  - [terra](https://rspatial.github.io/terra/)
  - [terra guide](https://rspatial.r-universe.dev/terra)
  - [Using R in Terra](https://www.youtube.com/watch?v=MHkLwATIchk)
- **tmap** `(layout)`
  - tmap creates thematic maps in R, designed specifically for visualizing spatial data like sf objects with a syntax inspired by ggplot2's layered approach. It supports both static m…
  - [tmap: thematic maps in R](https://r-tmap.github.io/tmap/)
  - [Create Beautiful Thematic Maps with tmap](https://r-graph-gallery.com/package/tmap.html)
- **leaflet**
  - leaflet creates interactive, web-based maps in R, built on top of the popular Leaflet.js JavaScript library. Unlike static maps, leaflet maps let viewers pan, zoom, and click on i…
  - [An R Interface to Leaflet Maps](https://rstudio.github.io/leaflet/)
  - [Interactive Maps with leaflet in R](https://r-graph-gallery.com/package/leaflet.html)
  - [R Leaflet package | R Leaflet Tutorial](https://www.youtube.com/playlist?list=PL6wLL_RojB5y8uL3uuIMnJ6JoTIFywQ-r)

## 22. Network Analysis

Network analysis studies relationships between entities, represented as a graph of nodes connected by edges, such as people connected by friendships or web pages connected by links. It covers identifying influential nodes, detecting clusters or communities wi…

  - [Network Analysis using R](https://ladal.edu.au/tutorials/network_analysis/network_analysis.html)
  - [Network Analysis in R](https://bookdown.org/jdholster1/idsr/network-analysis.html)
  - [Introduction to Network Analysis Tools in R](https://statnet.org/workshop-intro-sna-tools/)
  - [Social Network Analysis: A Beginner's Lab in R](https://www.youtube.com/playlist?list=PL1M5TsfDV6VsyfMHfkDcUW71ADKcUNCUI)

- **igraph**
  - igraph is the standard R package for building, analyzing, and visualizing network graphs. It provides tools for calculating centrality measures, detecting communities, and computi…
  - [igraph](https://r.igraph.org/)
  - [igraph guide](https://robwiederstein.github.io/network_analysis/igraph.html)
  - [Statistical network analysis in R (igraph) and Python](https://www.youtube.com/watch?v=yhRvta6mGnQ)
- **tidygraph** `(layout)`
  - tidygraph applies tidyverse conventions to network data, letting you manipulate graph nodes and edges using familiar dplyr-style verbs instead of igraph's more specialized syntax.…
  - [tidygraph](https://tidygraph.data-imaginist.com/)
  - [Tidy Network Analysis in R](https://schochastics.github.io/tidynetAnaR/)
  - [Making network graphs in R - ggraph and tidygraph introduction](https://www.youtube.com/watch?v=geYZ83Aidq4)
- **sf** `(layout)`
  - sf handles vector spatial data in R, representing points, lines, and polygons, such as store locations or country boundaries. It's built around simple features, a standard format…
  - [Simple Features for R](https://r-spatial.github.io/sf/)
  - [Plot and manipulate geographic features with sf](https://r-graph-gallery.com/package/sf.html)
  - [Create maps using the sf package in R programming](https://www.youtube.com/watch?v=F0ZRYo4SUb8)

## 23. Big Data Tools

Big data tools handle datasets too large or too slow to work with comfortably using standard R data manipulation. They include techniques for parallelizing computation and connecting to distributed processing systems.

  - [What is big data?](https://www.okanbulut.com/bigdata/intro.html)
  - [Super Saiyan Data Skills: Mastering Big Data with R](https://www.r-bloggers.com/2024/04/super-saiyan-data-skills-mastering-big-data-with-r/)
  - [Efficient Techniques for Large Data Handling in R: A Comprehensive Guide](https://medium.com/@melsiddieg/efficient-techniques-for-large-data-handling-in-r-a-comprehensive-guide-8a3173cc6b1c)

- **Parallel Computing**
  - Parallel computing splits a computational task across multiple processor cores at once, rather than running everything sequentially, cutting the total time for tasks that can be b…
  - [Parallel Computation](https://bookdown.org/rdpeng/rprogdatascience/parallel-computation.html)
  - [Quick Intro to Parallel Computing in R](https://nceas.github.io/oss-lessons/parallel-computing-in-r/parallel-computing-in-r.html)
  - [Parallel Computing in R](https://www.youtube.com/watch?v=_5hXQPTW-wU)
- **Sparklyr**
  - Sparklyr connects R to Apache Spark, a distributed computing framework built for processing datasets far too large to fit in memory on a single machine. It lets you write familiar…
  - [Sparklyr](https://spark.posit.co/)
  - [What is Sparklyr?](https://www.databricks.com/blog/what-is-sparklyr)
  - [Spark in R Masterclass | Featuring sparklyr & shiny](https://www.youtube.com/watch?v=rJawNrD3xlU)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Package Management

- **Installing Packages**
  - Installing packages adds functionality to R beyond what comes built in, using the base function `install.packages()` to download and install from CRAN. Running `install.packages("…
- **CRAN**
  - CRAN, the Comprehensive R Archive Network, is R's official package repository, hosting tens of thousands of vetted packages. Packages published on CRAN go through basic automated…
- **renv**
  - renv manages package versions on a per-project basis instead of one shared library for your whole machine. It records the exact package versions a project uses in a lockfile, so a…

### IDEs

- **pak**
  - pak is a newer package installer for R designed to replace `install.packages()` with something faster and more reliable. It parallelizes downloads, caches packages locally so rein…
- **VS Code**
  - VS Code is a general-purpose code editor from Microsoft that supports R through extensions rather than built-in features. It fits projects where R is just one part of a larger cod…

### Publish Your Work

- **RStudio**
  - RStudio is the most established integrated development environment for R, combining a script editor, console, plot viewer, and package tools in one window. It has deep, mature sup…
- **Positron**
  - Positron is a newer IDE from Posit, built on the same underlying technology as VS Code but tailored for data science work in R and Python. It combines a modern, extensible editor…
- **Quarto**
  - Quarto is a publishing system that renders documents combining text, code, and code output into formats like HTML, PDF, or Word. It works across multiple languages, including R, P…
- **R Markdown**
  - R Markdown documents mix Markdown-formatted text with chunks of R code, rendering into HTML, PDF, or Word output with the code's results embedded directly. It predates Quarto and…
- **Integer**
  - Integers are whole numbers stored more compactly than numeric values, created by appending an `L` to a number, like `5L`. They matter when memory efficiency counts, since integers…
- **Logical**
  - Logical values represent true or false, written as `TRUE` and `FALSE`. They result from comparisons like `5 > 3` and drive conditional logic throughout R code, such as `if` statem…
- **Recursion**
  - Recursion is when a function calls itself, typically to break a problem into smaller versions of the same problem until it reaches a simple base case. A classic example is calcula…

### Other side boxes

- **Operators**
  - Arithmetic operators handle basic math, like `+`, `-`, `*`, and `/`. Relational operators compare values and return a logical result, like `==` and `<`. Logical operators combine…
- **Vectors**
  - A vector is R's most basic data structure: an ordered collection of values that all share the same type. Nearly everything in R is built on vectors, including single values, which…
- **Tibbles**
  - A tibble is a modern variant of the data frame, introduced by the tidyverse, with a few behavioral differences designed to reduce surprises. Tibbles print more usefully in the con…
- **dplyr**
  - dplyr provides a small set of verbs for the most common data manipulation tasks: filtering rows, selecting columns, arranging order, and summarizing groups. These verbs are design…
- **readr**
  - readr provides fast, consistent functions for reading flat files like CSVs into R, such as `read_csv()`, as an improvement over base R's equivalent functions. It handles more edge…
- **tibble**
  - tibble is the tidyverse package that defines and supports the tibble data structure, a modern variant of the data frame. It provides functions for creating tibbles directly, conve…
- **Window Functions**
  - Window functions calculate a value for each row based on a set of related rows, without collapsing the data the way summarizing does. Ranking each row within its group, calculatin…
- **Joins**
  - Joins combine two data frames based on matching values in one or more shared columns, similar to joins in SQL. An inner join keeps only rows with matches in both tables, a left jo…
- **Descriptive Statistics**
  - Descriptive statistics summarize the basic characteristics of a dataset: central tendency, spread, and shape. They form the foundation for almost every deeper statistical techniqu…
- **Probability Distributions**
  - A probability distribution describes how likely different outcomes are for a random variable, such as the normal distribution or the binomial distribution for counting successes i…
- **Sampling**
  - Sampling covers the different methods for selecting a subset of a population to study, when studying the entire population isn't feasible, including simple random, stratified, and…
- **Hypothesis Testing**
  - Hypothesis testing provides a formal framework for deciding whether an observed pattern in data is likely real or could plausibly have occurred by chance alone. It starts with a n…
- **Time Series Analysis**
  - Time series analysis studies data collected sequentially over time, where the order of observations carries meaning that would be lost if the rows were shuffled. It involves ident…

### Working with Data

- **ggplot2**
  - ggplot2 is the tidyverse's plotting package, built around the grammar of graphics, which describes any plot as a combination of data, a coordinate system, and layered elements map…
- **tidyr**
  - tidyr handles reshaping data between different layouts, most notably converting between wide and long formats with `pivot_longer()` and `pivot_wider()`. Many statistical functions…
- **purrr**
  - purrr applies a function to each element of a list or vector and collects the results, similar in spirit to base R's apply family but with more consistent, predictable behavior. I…
- **lubridate**
  - lubridate makes working with dates and times considerably easier than base R alone. Functions like `ymd()`, `mdy()`, and `dmy()` parse dates written in different common formats wi…
- **Filter, Query, Arrange**
  - Filtering keeps rows matching a condition, querying more broadly covers selecting the specific subset of data you need, and arranging sorts rows by one or more columns. In dplyr,…
- **Mutate & Transform**
  - Mutating adds new columns or changes existing ones in a data frame, calculating values across every row based on an expression you specify. Multiple new columns can be created in…

### Data Type Conversion

- **CSV**
  - CSV files store tabular data as plain text with values separated by commas, making them one of the most universal formats for exchanging data between tools. Base R can read them w…
- **Text**
  - Plain text files store unstructured or loosely structured data without the strict comma or tab delimiters of a CSV or TSV file. Reading them into R might mean reading line by line…
- **APIs**
  - Web APIs let you request data over the internet from another service, typically returning it in JSON format. Fetching data from an API in R usually means making an HTTP request wi…
- **Casting Types**
  - Casting converts a column to the correct type, such as turning character `"42"` into the numeric value `42`. Data often arrives in the wrong type for analysis, especially numbers…
- **Parsing Dates**
  - Parsing dates handles the extra complexity of date formats, since something like "01/02/2024" could mean different things depending on locale conventions. Getting the format speci…

### String Cleaning

- **Encoding Categories**
  - Encoding categories turns text labels into R's factor type, giving categorical data the structure needed for modeling and certain visualizations. It also involves deciding on the…
- **strip, replace, split**
  - Stripping removes leading or trailing whitespace from text, replacing swaps out unwanted characters or patterns for something else, and splitting breaks a single string into multi…

### Missing Values

- **isnull, isna**
  - Detecting missing values in R relies on `is.na()`, since direct comparison like `NA == NA` doesn't return `TRUE` the way you might expect. This function returns a logical vector m…

### Outlier Detection

- **Dropping vs. Imputing**
  - Once missing values are found, you have to decide whether to drop rows containing them, which is simple but can lose real information, or impute them, replacing missing values wit…
- **Forward / Backward Fill**
  - Forward and backward fill are common in time series data, carrying the last known value forward or the next known value backward to fill gaps. This assumes a value likely stayed t…
- **IQR**
  - The IQR method for detecting outliers flags values that fall well below or above the interquartile range, the range between the 25th and 75th percentile of the data. It's a robust…
- **Z-score**
  - The Z-score method flags values a certain number of standard deviations away from the mean, commonly using a threshold like 2 or 3. It works well for roughly normally distributed…
- **Visual Inspection**
  - Visual inspection uses plots, most often boxplots or scatterplots, to spot outliers by eye rather than through a fixed numeric rule. This often reveals context that purely numeric…

### Data Visualization

- **Working with Data Tables**
  - Working with data tables means using the data.table package's syntax and conventions for fast, memory-efficient data manipulation on large datasets. It uses a distinctive bracket-…
