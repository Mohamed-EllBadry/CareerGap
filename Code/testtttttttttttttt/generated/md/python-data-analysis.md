# Python for Data Analysis

**Track:** `python-data-analysis`
**Type:** skill
**Source stats:** 112 content boxes, 54 content edges, 15 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Functions & Methods

Functions are reusable blocks of code that take inputs, perform operations, and return outputs. They encapsulate cleaning steps, transformations, and calculations that need to be applied consistently. Python supports built-in functions, user-defined functions…

  - [Python Functions](https://www.w3schools.com/python/python_functions.asp)
  - [Python Methods, Functions, & Libraries](https://mode.com/python-tutorial/python-methods-functions-and-libraries)
  - [Functions in Python are easy](https://www.youtube.com/watch?v=89cGQjB5R4M)

- **Built-in Functions**
  - Python's built-in functions are available without any imports and cover common operations: `len()`, `sum()`, `min()`, `max()`, `sorted()`, `enumerate()`, `zip()`, `map()`, `filter…
  - [Built-in Functions](https://docs.python.org/3/library/functions.html)
  - [Master Python Filter: Syntax, Examples, and Best Practices](https://roadmap.sh/python/filter)
  - [All 71 built-in Python functions](https://www.youtube.com/watch?v=7Qu_KXc7xSI)
- **Defining Functions**
  - User-defined functions are created with the `def` keyword and encapsulate reusable logic. A function takes parameters, executes a body, and returns a value with `return`. Writing…
  - [Python Return Multiple Values: 4 Methods & Examples](https://roadmap.sh/python/return-multiple-values)
  - [Python Functions - Visually Explained](https://www.youtube.com/watch?v=KW6qncswzHw)
- **args & kwargs**
  - `*args` allows a function to accept any number of positional arguments as a tuple. `**kwargs` allows any number of keyword arguments as a dictionary. They make functions flexible…
  - [Args and Kwargs in Python – Function Calling Made Easy](https://towardsdatascience.com/args-and-kwargs-in-python-function-calling-made-easy-acfe736f988a/)
  - [Python args & kwargs](https://www.w3schools.com/python/python_args_kwargs.asp)
  - [Python *ARGS & **KWARGS are awesome!](https://www.youtube.com/watch?v=Vh__2V2tXUM)
- **Lambda Functions**
  - Lambda functions are anonymous, single-expression functions defined with the `lambda` keyword. They are used for short, throwaway operations, particularly as arguments to function…
  - [Python Lambda](https://www.w3schools.com/python/python_lambda.asp)
  - [Python Lambda Functions Explained](https://www.youtube.com/watch?v=HQNiSfb795A)

## 2. Introduction

Python is the dominant language for data analysis due to its readable syntax, rich ecosystem of libraries, and strong community support. Getting started requires understanding the core language features: operators, data types, control flow, and data structure…

  - [Python for Data Analysis](https://www.lkhibra.ma/books/Python-for-Data-Analysis.pdf)
  - [What Does a Data Analyst Do?](https://roadmap.sh/data-analyst/what-does-a-data-analyst-do)
  - [How Long Does It Really Take To Learn Python? My Experience](https://roadmap.sh/python/how-long-does-it-take-to-learn)
  - [Python for Data Analytics - Full Course for Beginners](https://www.youtube.com/watch?v=wUSDVGivd-8)

- **Operators**
  - Operators are symbols that perform operations on values and variables. Python supports arithmetic, comparison, and logical operators, each serving a different purpose in data anal…
  - [Python Operators](https://www.w3schools.com/python/python_operators.asp)
  - [Python Operators from Scratch!!! – A Beginner’s Guide](https://towardsdatascience.com/python-operators-from-scratch-a-beginners-guide-8471306f4278/)
  - [Python Tutorial for Beginners | Operators in Python](https://www.youtube.com/watch?v=v5MR5JnKcZI)
- **Printing Variables**
  - Printing variables is done with Python's built-in `print()` function. During analysis, printing intermediate values helps verify that transformations are working as expected. F-st…
  - [Variables in Python: Usage and Best Practices](https://realpython.com/python-variables/)
  - [Python Print New Line: Methods, Examples, and Best Practices](https://roadmap.sh/python/print-new-line)
  - [Python Multiline Strings: The Complete Guide](https://roadmap.sh/python/multiline-strings)
  - +1 more
- **Loops**
  - Loops execute a block of code repeatedly. Python provides `for` loops for iterating over sequences and `while` loops for condition-based repetition. They are used for batch proces…
  - [Python while Loops: Repeating Tasks Conditionally](https://realpython.com/python-while-loop/)
  - [Python for Loops: The Pythonic Way](https://realpython.com/python-for-loop/#the-guts-of-the-python-for-loop)
  - [Understand Loops in Python with One Article](https://towardsdatascience.com/understand-loops-in-python-with-one-article-bace2ddba789/)
  - +1 more

## 3. Environment Setup

Setting up a proper Python environment for data analysis involves choosing a package manager, managing dependencies, and selecting a development environment. A well-configured environment ensures reproducibility and avoids package conflicts. The main tools ar…

  - [How to Set Environment Variables in Python (Step-by-Step)](https://roadmap.sh/python/set-environment-variable)
  - [Setting Up A Python Environment for Data Analysis and Machine Learning](https://www.youtube.com/watch?v=NDFMa5FSQuI)

*No subtopics.*

## 4. SQL Fundamentals

SQL (Structured Query Language) is the standard language for querying relational databases. Data analysts use SQL to extract, filter, aggregate, and join data from databases before loading it into Python for further analysis. Python provides several libraries…

  - [SQL Tutorial - Mode](https://www.thoughtspot.com/sql-tutorial)
  - [SQL Tutorial](https://www.sqltutorial.org/)
  - [SQL Tutorial - Full Database Course for Beginners](https://www.youtube.com/watch?v=HXV3zeQKqGY)

- **SQLAlchemy**
  - SQLAlchemy is a Python SQL toolkit and object-relational mapper (ORM) that provides a unified interface for connecting to many database backends including PostgreSQL, MySQL, SQLit…
  - [SQLAlchemy](https://www.sqlalchemy.org/)
  - [Mastering SQLAlchemy: A Comprehensive Guide for Python Developers](https://medium.com/@ramanbazhanau/mastering-sqlalchemy-a-comprehensive-guide-for-python-developers-ddb3d9f2e829)
  - [SQLAlchemy: The BEST SQL Database Library in Python](https://www.youtube.com/watch?v=aAy-B6KPld8)
- **Pandas**
  - Pandas integrates with SQL through `pd.read_sql()`, which executes a SQL query against a database connection and returns the result as a DataFrame. This allows analysts to leverag…
  - [pandas.read_sql](https://pandas.pydata.org/docs/reference/api/pandas.read_sql.html)
  - [Read Write Data From Database (read_sql, to_sql)](https://www.youtube.com/watch?v=M-4EpNdlSuY)

## 5. NumPy

NumPy is the foundational numerical computing library for Python. It provides the `ndarray`, a fast, multi-dimensional array, and a comprehensive library of mathematical functions that operate on arrays without Python loops. NumPy underpins Pandas, Scikit-lea…

  - [NumPy quickstart](https://numpy.org/doc/stable/user/quickstart.html)
  - [NumPy Tutorial](https://www.w3schools.com/python/numpy/default.asp)
  - [NumPy for Absolute Beginners: A Project-Based Approach to Data Analysis](https://towardsdatascience.com/numpy-for-absolute-beginners-a-project-based-approach-to-data-analysis/)
  - [Python NumPy Tutorial for Beginners](https://www.youtube.com/watch?v=QUT1VHiLmmI)

- **Arrays & ndarray**
  - The `ndarray` is NumPy's core data structure: a multi-dimensional, homogeneously typed array stored in contiguous memory. It supports element-wise operations, broadcasting, and ve…
  - [NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html)
  - [numpy.array](https://numpy.org/doc/stable/reference/generated/numpy.array.html)
  - [Ultimate Guide to NumPy Arrays](https://www.youtube.com/watch?v=lLRBYKwP8GQ&pp=ygUMbnVtcHkgYXJyYXlz)
- **Array Operations**
  - NumPy supports a wide range of array operations: element-wise arithmetic, aggregation functions (`sum`, `mean`, `std`, `min`, `max`), reshaping, stacking, and splitting. These ope…
  - [NumPy Arithmetic Array Operations](https://www.programiz.com/python-programming/numpy/basic-array-operations)
  - [Doing Math with Arrays](https://towardsdatascience.com/introducing-numpy-part-4-doing-math-with-arrays-5e77ac595641/)
  - [Ultimate Guide to NumPy Arrays](https://www.youtube.com/watch?v=lLRBYKwP8GQ)
- **Indexing & Slicing**
  - Indexing and slicing are techniques used to access, extract, or modify specific elements within a NumPy array. Indexing refers to selecting a single item based on its position, ty…
  - [Indexing on ndarrays](https://numpy.org/doc/stable/user/basics.indexing.html)
  - [NumPy Array Indexing](https://www.w3schools.com/python/numpy/numpy_array_indexing.asp)
  - [NumPy Array Slicing](https://www.w3schools.com/python/numpy/numpy_array_slicing.asp)
  - +1 more
- **Linear Algebra Basics**
  - NumPy provides linear algebra operations, including matrix multiplication (`np.dot`, `@`), matrix inversion, determinants, and eigenvalues. These are used in statistics (covarianc…
  - [Numpy Linear Algebra](https://www.programiz.com/python-programming/numpy/linear-algebra)
  - [Matrix Multiplication in Python: The Complete Decision Guide](https://roadmap.sh/python-data-analysis/matrix-multiplication)
  - [Learn NumPy in 1 hour! 🔢](https://www.youtube.com/watch?v=VXU4LSAQDSc)
- **Reading Data** `(layout)`
  - Pandas provides functions to load data from many formats: `pd.read_csv()`, `pd.read_excel()`, `pd.read_json()`, `pd.read_parquet()`, `pd.read_sql()`, and others. Each function ret…
  - [How do I read and write tabular data?](https://pandas.pydata.org/docs/getting_started/intro_tutorials/02_read_write.html)
  - [Pandas 101: How to Read Data from Multiple Sources](https://riyoma.medium.com/pandas-101-how-to-read-data-from-multiple-sources-ba75e5497ad5)
  - [Reading in Files in Pandas | Python Pandas Tutorials](https://www.youtube.com/watch?v=dUpyC40cF6Q)
- **Random Module**
  - NumPy's `random` module generates pseudorandom numbers and samples. It provides functions for creating random arrays, sampling from distributions (normal, uniform, binomial), and…
  - [Random Numbers in NumPy](https://www.w3schools.com/python/numpy/numpy_random.asp)
  - [Numpy Random](https://www.programiz.com/python-programming/numpy/random)
  - [Random numbers in NumPy are easy! 🎲](https://www.youtube.com/watch?v=Ql5zGPtxlHY&pp=ygUNIG51bXB5IHJhbmRvbQ%3D%3D)
- **Indexing & Slicing** `(layout)`
  - Pandas provides two primary indexing systems: `.loc[]` for label-based selection and `.iloc[]` for position-based selection. Both work on rows, columns, or both simultaneously. Bo…
  - [pandas.DataFrame.loc](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.loc.html)
  - [pandas.DataFrame.iloc](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.iloc.html)
  - [Iloc vs Loc in Pandas: A Guide with Examples](https://www.analyticsvidhya.com/blog/2026/03/iloc-vs-loc-in-pandas/)
  - +1 more

## 6. Pandas

Pandas is the primary data manipulation library for Python. It provides two core data structures: Series (one-dimensional) and DataFrame (two-dimensional tabular data). Pandas supports loading data from many formats, cleaning, transforming, grouping, merging,…

  - [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html)
  - [Pandas Tutorial](https://www.w3schools.com/python/pandas/)
  - [Learn Pandas in 1 hour! 🐼](https://www.youtube.com/watch?v=VXtjG_GzO7Q)

- **Polars**
  - Polars is a fast DataFrame library for Python written in Rust. It is designed as a high-performance alternative to Pandas, with a more consistent API and significantly better perf…
  - [Getting started](https://docs.pola.rs/user-guide/getting-started/)
  - [Learning the Polars DataFrame Library!](https://www.youtube.com/watch?v=OTVDmA6CRlQ)

## 7. Reading Web Data

Reading web data involves fetching data from URLs, REST APIs, and web pages directly into Python. This allows analysis workflows to incorporate live or frequently updated data without manual downloads. The main tools are the `requests` library for APIs and `B…

  - [An Efficient Way to Read Data from the Web Directly into Python](https://medium.com/data-science/an-efficient-way-to-read-data-from-the-web-directly-into-python-a526a0b4f4cb)

- **APIs with requests**
  - The `requests` library is the standard Python tool for making HTTP requests. It is used to call REST APIs that return JSON or XML data. A typical workflow involves calling `reques…
  - [Python Requests Module](https://www.w3schools.com/python/module_requests.asp)
  - [Python's Requests Library (Guide)](https://realpython.com/python-requests/)
  - [Master Python Requests In 15 Minutes. Call Any API](https://www.youtube.com/watch?v=Xnbef8F_Yfc)
- **BeautifulSoup**
  - BeautifulSoup is a Python library for parsing HTML and XML documents. It provides methods for navigating the document tree, searching for elements by tag, class, or attribute, and…
  - [Beautiful Soup Documentation](https://beautiful-soup-4.readthedocs.io/en/latest/)
  - [Beautiful Soup: Build a Web Scraper With Python](https://realpython.com/beautiful-soup-web-scraper-python/)
  - [Web Scraping with Python - Beautiful Soup Crash Course](https://www.youtube.com/watch?v=XVv6mJpFOb0)

## 8. Reading Local Files

Reading local files loads data stored on disk into Python for analysis. Pandas supports the most common file formats used in data work. The right function to use depends on the file format, and parameters like delimiter, encoding, and header row often need to…

  - [pandas: How to Read and Write Files](https://realpython.com/pandas-read-write-files/)
  - [How to Navigate File Paths: Reading Data With Pandas](https://www.youtube.com/watch?v=39pwKSJ7T1Y)

- **CSV**
  - CSV (Comma-Separated Values) is the most common format for tabular data exchange. `pd.read_csv()` loads a CSV file into a DataFrame and accepts dozens of parameters for handling s…
  - [pandas.read_csv](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html)
  - [Pandas Read CSV](https://www.w3schools.com/python/pandas/pandas_csv.asp)
  - [How to Read a CSV file into a Pandas DataFrame](https://www.youtube.com/watch?v=4YI9z1qUpew)
- **JSON**
  - JSON (JavaScript Object Notation) is a text format for structured data commonly returned by APIs. `pd.read_json()` converts JSON into a DataFrame, though nested structures often r…
  - [pandas.read_json](https://pandas.pydata.org/docs/reference/api/pandas.read_json.html)
  - [Pandas Read JSON](https://www.w3schools.com/python/pandas/pandas_json.asp)

## 9. Data Cleaning

Data cleaning identifies and resolves quality issues in raw data so it is accurate and consistent enough for analysis. In Python, cleaning is done primarily with Pandas and string processing tools. Common tasks include handling missing values, fixing data typ…

  - [Complete Guide to Data Cleaning in Python](https://www.dataquest.io/guide/data-cleaning-in-python-tutorial/)
  - [Pandas Data Cleaning](https://www.w3schools.com/python/pandas/pandas_cleaning.asp)
  - [Data Cleaning in Pandas | Python Pandas Tutorials](https://www.youtube.com/watch?v=bDhvCp3_lYw)

*No subtopics.*

## 10. Exploratory Data Analysis

Exploratory Data Analysis (EDA) is the process of examining a dataset to understand its structure, distributions, and relationships before formal modeling. It combines descriptive statistics and visualizations to surface patterns, anomalies, and hypotheses. E…

  - [Exploratory Statistical Data Analysis with a Real Dataset using Pandas](https://medium.com/data-science/exploratory-statistical-data-analysis-with-a-real-dataset-using-pandas-208007798b92)
  - [Pandas Profiling – Easy Exploratory Data Analysis in Python](https://towardsdatascience.com/pandas-profiling-easy-exploratory-data-analysis-in-python-65d6d0e23650/)
  - [Exploratory Data Analysis in Pandas | Python Pandas Tutorials](https://www.youtube.com/watch?v=Liv6eeb1VfE)

*No subtopics.*

## 11. Matplotlib

Matplotlib is Python's foundational plotting library. It provides a MATLAB-like interface for creating static, animated, and interactive visualizations. While more verbose than higher-level libraries, Matplotlib offers the most control over every aspect of a…

  - [Matplotlib Tutorials](https://matplotlib.org/stable/tutorials/index.html)
  - [Matplotlib Tutorial](https://www.w3schools.com/python/matplotlib_intro.asp)
  - [Matplotlib Full Python Course - Data Science Fundamentals](https://www.youtube.com/watch?v=OZOOLe2imFo)

- **Plot Categories**
  - Matplotlib supports a wide range of plot types: line plots (`plot`), bar charts (`bar`, `barh`), scatter plots (`scatter`), histograms (`hist`), box plots (`boxplot`), pie charts…
  - [Plot types](https://matplotlib.org/stable/plot_types/index.html)
  - [Python Gallery: Matplotlib](https://python-graph-gallery.com/matplotlib/)
  - [Matplotlib: Part 3. Exploring Different Plot Types](https://medium.com/@ebimsv/mastering-matplotlib-3-exploring-different-plot-types-bd13d18ff613)
- **Subplots and figures**
  - Matplotlib's `Figure` is the top-level container, and `Axes` objects are the individual plots within it. `plt.subplots(rows, cols)` creates a grid of axes for displaying multiple…
  - [Create multiple subplots using plt.subplots](https://matplotlib.org/stable/gallery/subplots_axes_and_figures/subplots_demo.html)
  - [Matplotlib: Part 4. Subplots, Layouts, and Advanced Customizations](https://medium.com/@ebimsv/mastering-matplotlib-part-4-subplots-layouts-and-advanced-customizations-2f07c4a99e80)
  - [Introduction to Multi-figure Layouts](https://codesignal.com/learn/courses/customizing-and-styling-plots/lessons/multi-figure-layouts-with-matplotlib)
- **Customizing Plots**
  - Matplotlib allows extensive customization: titles with `set_title()`, axis labels with `set_xlabel()` / `set_ylabel()`, tick formatting, color palettes, line styles, font sizes, l…
  - [Advanced Matplotlib: Design & Customize Visualizations](https://www.coursera.org/learn/advanced-matplotlib-design-customize-visualizations)
  - [Customizing Plots](https://apxml.com/courses/intermediate-python-programming-ml/chapter-4-data-visualization-matplotlib-seaborn/matplotlib-customization)
  - [3 Tricks to Prettify Matplotlib Plots](https://towardsdatascience.com/3-tricks-to-prettify-matplotlib-plots-d0a73b861c09/)
  - +1 more
- **Saving figures**
  - Figures are saved to disk with `plt.savefig('filename.png', dpi=300, bbox_inches='tight')`. Supported formats include PNG, PDF, SVG, and JPEG. Saving high-resolution figures is im…
  - [matplotlib.pyplot.savefig](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.savefig.html)
  - [How to save a matplotlib figure and fix text cutting off || Matplotlib Tips](https://www.youtube.com/watch?v=C8MT-A7Mvk4)

## 12. Seaborn

Seaborn is a Python visualization library built on Matplotlib that provides a higher-level interface for statistical graphics. It handles common plot types with less code and integrates tightly with Pandas DataFrames. Seaborn is particularly strong for visual…

  - [Seaborn Tutorials](https://seaborn.pydata.org/tutorial.html)
  - [Introduction to Seaborn for dataviz with Python](https://python-graph-gallery.com/seaborn/)
  - [Data Visualisation Tutorial Using Seaborn](https://towardsdatascience.com/data-visualisation-tutorial-using-seaborn-26e1ef9043db/)
  - [Introduction to Seaborn](https://www.youtube.com/watch?v=vaf4ir8eT38&list=PLtPIclEQf-3cG31dxSMZ8KTcDG7zYng1j)

- **Distribution plots**
  - Seaborn's distribution plots visualize the distribution of one or two variables. `sns.histplot()` and `sns.kdeplot()` show the shape of a single variable's distribution. `sns.disp…
  - [Visualizing distributions of data](https://seaborn.pydata.org/tutorial/distributions.html)
- **Categorical Plots**
  - Seaborn's categorical plots visualize the relationship between a numeric variable and one or more categorical variables. `sns.boxplot()`, `sns.violinplot()`, `sns.barplot()`, `sns…
  - [Visualizing categorical data](https://seaborn.pydata.org/tutorial/categorical.html)
- **Regression Plots**
  - Seaborn's regression plots visualize the relationship between two numeric variables with a fitted regression line. `sns.regplot()` plots data points and a linear regression fit wi…
  - [Visualizing statistical relationships](https://seaborn.pydata.org/tutorial/relational.html)
  - [Seaborn Relplot in Python: Visualising Relationships in Data](https://towardsdatascience.com/seaborn-relplot-in-python-visualising-relationships-in-data-ee39138d53aa/)
  - [Seaborn scatter plot | How to make and style a scatterplot in Python seaborn](https://www.youtube.com/watch?v=4yz4cMXCkuw)
- **Heatmaps**
  - `sns.heatmap()` visualizes matrix-style data using color intensity. It is most commonly used to display correlation matrices and pivot tables. Color maps, annotations, and masking…
  - [seaborn.heatmap](https://seaborn.pydata.org/generated/seaborn.heatmap.html)
  - [Data Visualization with Seaborn: Heatmaps](https://medium.com/@1zeyneper/data-visualization-with-seaborn-heatmaps-58abfadd79d5)
  - [Seaborn heatmap | How to make a heatmap in Python Seaborn and adjust the heatmap style](https://www.youtube.com/watch?v=0U9cs2V-Mqc)
- **Customizing Plots**
  - Seaborn plots are customized through function parameters (palette, hue, size, style) and by accessing the underlying Matplotlib axes after creation. `sns.set_theme()` and `sns.set…
  - [Controlling figure aesthetics](https://seaborn.pydata.org/tutorial/aesthetics.html)
  - [5 Ways to Transform Your Seaborn Data Visualisations](https://towardsdatascience.com/5-ways-to-transform-your-seaborn-data-visualisations-1ed2cb484e38/)

## 13. Interactive Visualization

Interactive visualizations allow users to explore data by hovering, zooming, panning, and filtering directly in the chart. They are more engaging than static plots for dashboards and reports where the audience needs to examine specific data points. Python's m…

  - [Top 10 Python Data Visualization Libraries](https://reflex.dev/blog/top-10-data-visualization-libraries/)
  - [4 Key Players in Python Data Visualization Ecosystem: Matplotlib, Seaborn, Altair, and Plotly](https://towardsdatascience.com/4-key-players-in-python-data-visualization-ecosystem-matplotlib-seaborn-altair-and-plotly-23ae37a68227/)

- **Plotly**
  - Plotly is a Python library for creating interactive charts and dashboards. It produces web-based visualizations using JavaScript under the hood, with a Python API. Plotly Express…
  - [Getting Started with Plotly in Python](https://plotly.com/python/getting-started/)
  - [Plotly Python Graphing Library Fundamentals](https://plotly.com/python/plotly-fundamentals/)
  - [Plotly Tutorial - Basics in 7 Minutes!](https://www.youtube.com/watch?v=PqUaDvbczbI)

## 14. Dashboards

Dashboards combine multiple visualizations and controls into a single interface for monitoring and exploring data. Python provides several tools for building data dashboards that can be shared as web applications without requiring frontend development skills.…

  - [Visit the Dedicated BI Analyst Roadmap](https://roadmap.sh/bi-analyst)
  - [What is a dashboard? A complete overview](https://www.tableau.com/dashboard/what-is-dashboard)

- **Streamlit** `(layout)`
  - Streamlit is an open-source Python framework for building interactive data applications with minimal code. A Streamlit app is a Python script where each widget (slider, dropdown,…
  - [Tutorials](https://docs.streamlit.io/develop/tutorials)
  - [Getting Started with Streamlit](https://www.pythonguis.com/tutorials/getting-started-with-streamlit/)
  - [Streamlit: The Fastest Way To Build Python Apps?](https://www.youtube.com/watch?v=D0D4Pa22iG0)
- **Dash**
  - Dash is a Python framework for building analytical web applications, developed by Plotly. It combines Plotly charts with reactive UI components and runs as a Flask web server. Das…
  - [Dash in 20 Minutes](https://dash.plotly.com/tutorial)
  - [Introduction to Dash Plotly - Data Visualization in Python](https://www.youtube.com/watch?v=hSPmj7mK6ng)
- **Power BI / Tableau**
  - Power BI and Tableau are enterprise BI platforms for building interactive dashboards and reports. Python integrates with both: Power BI supports Python visuals and data transforma…
  - [Power BI Tutorials for Beginners](https://www.youtube.com/playlist?list=PLUaB-1hjhk8HqnmK0gQhfmIdCbxwoAoys)
  - [Learn Tableau in Under 2 hours](https://www.youtube.com/watch?v=j8FSP8XuFyk)

## 15. OOP for Data Analysis

Object-oriented programming (OOP) organizes code around classes and objects rather than standalone functions and procedures. A class defines a blueprint with attributes (data) and methods (behavior), and objects are instances of that class. For data analysis…

  - [Object-Oriented Programming (OOP) in Python](https://towardsdatascience.com/object-oriented-programming-oop-in-python-56b1f3229c0f/)
  - [How data scientists can leverage object oriented programming (OOP)](https://medium.com/@lawjimmy123/how-data-scientists-can-leverage-object-oriented-programming-oop-design-pattern-to-write-better-699166910882)
  - [Object-Oriented Programming (OOP) in Python](https://realpython.com/python3-object-oriented-programming/)

*No subtopics.*

## 16. Statistics & ML

Python has a rich ecosystem of libraries for statistical analysis and machine learning. SciPy extends NumPy with statistical tests, optimization, and signal processing. Scikit-learn provides a consistent API for building, evaluating, and deploying machine lea…

  - [Python Statistics Fundamentals: How to Describe Your Data](https://realpython.com/python-statistics/)
  - [Mastering Probability and Statistics in Python](https://www.youtube.com/playlist?list=PLVgEzPHodXi1wT9OK8B_W6Hs8Xc-gaG6N)
  - [Machine Learning Tutorial Python | Machine Learning For Beginners](https://www.youtube.com/playlist?list=PLeo1K3hjS3uvCeTYTeyfe0-rN5r8zn9rw)

- **SciPy**
  - SciPy is a scientific computing library built on NumPy. It provides modules for statistics (`scipy.stats`), optimization (`scipy.optimize`), linear algebra, signal processing, and…
  - [SciPy User Guide](https://docs.scipy.org/doc/scipy/tutorial/)
  - [SciPy Tutorial](https://www.w3schools.com/python/scipy/index.php)
  - [SciPy Tutorial: For Physicists, Engineers, and Mathematicians](https://www.youtube.com/watch?v=jmX4FOUEfgU)
- **Scikit-learn**
  - Scikit-learn is the standard machine learning library for Python. It provides a consistent API for classification, regression, clustering, dimensionality reduction, model selectio…
  - [Scikit-learn](https://scikit-learn.org/stable/)
  - [Scikit-learn Crash Course - Machine Learning Library for Python](https://www.youtube.com/watch?v=0B5eIE_1vpU)

## 17. Geospatial Analysis

Geospatial analysis is the process of gathering, manipulating, and mapping data that is tied to specific geographic locations on the Earth's surface. It involves using tools and libraries to perform spatial operations, such as calculating distances between co…

  - [Introduction to Python for Geographic Data Analysis](https://pythongis.org/)
  - [Spatial analysis with Python](https://spatial-analytics.readthedocs.io/en/develop/lessons/L1/intro-to-python-geostack.html)
  - [GeoSpatial Analysis With Python For Beginners](https://www.youtube.com/watch?v=IRJC67zm6nk)

- **GeoPandas**
  - GeoPandas is an open-source library that extends the capabilities of pandas by allowing spatial operations on geometric types. It simplifies working with geospatial data by enabli…
  - [GeoPandas Docs](https://geopandas.org/en/stable/docs.html)
  - [Introduction to GeoPandas](https://geopandas.org/en/stable/getting_started/introduction.html)
  - [Geospatial Python - Full Course for Beginners with Geopandas](https://www.youtube.com/watch?v=0mWgVVH_dos)

## 18. Big Data Tools

Big data tools process datasets too large to fit in a single machine's memory using distributed or out-of-core computation. Dask and PySpark are the primary Python tools for scaling beyond what Pandas and NumPy can handle. They provide familiar DataFrame-like…

  - [4 Types of Big Data Technologies (+ Management Tools)](https://www.coursera.org/articles/big-data-technologies)

- **Dask**
  - Dask is a parallel computing library for Python that scales Pandas, NumPy, and Scikit-learn to larger-than-memory datasets. It breaks data into chunks and builds a task graph that…
  - [Dask Tutorial](https://tutorial.dask.org/)
  - [Intro to Dask](https://www.youtube.com/watch?v=z18qjLu-Mw4&list=PLeDTMczuyDQ8S73cdc0PrnTO80kfzpgz2)
- **PySpark**
  - PySpark is the Python API for Apache Spark, the distributed data processing engine. It allows Python code to run Spark jobs on clusters, processing datasets at the scale of teraby…
  - [PySpark Tutorials](https://spark.apache.org/docs/latest/api/python/tutorial/index.html)
  - [PySpark for Beginners: Beyond the Basics](https://towardsdatascience.com/pyspark-for-beginners-beyond-the-basics/)
  - [PySpark Tutorial](https://www.youtube.com/watch?v=wNRjR6Cds5s&list=PL2IsFZBGM_IHCl9zhRVC1EXTomkEp_1zm)

## 19. Data Pipelines

Data pipelines automate the sequence of steps that move and transform data from sources to destinations. They encapsulate the full workflow — ingestion, cleaning, transformation, and output — as code. Orchestration tools like Airflow schedule and monitor thes…

  - [What is a data pipeline?](https://www.ibm.com/think/topics/data-pipeline)
  - [Data Pipelines Explained](https://www.youtube.com/watch?v=6kEGUCrBEU0)

- **Airflow**
  - Apache Airflow is an open-source platform for authoring, scheduling, and monitoring data pipelines. Pipelines are defined as DAGs (Directed Acyclic Graphs) in Python, where each n…
  - [Airflow 101: Building Your First Workflow](https://airflow.apache.org/docs/apache-airflow/stable/tutorial/fundamentals.html)
  - [Introduction to Apache Airflow](https://www.dataquest.io/blog/introduction-to-apache-airflow/)
  - [Airflow Tutorial For Beginners (2026)](https://www.youtube.com/watch?v=IiczxlbQb8s)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Other side boxes

- **Arithmetic**
  - Arithmetic operators perform mathematical calculations: `+` (addition), `-` (subtraction), `*` (multiplication), `/` (division), `//` (floor division), `%` (modulo), and `**` (exp…
- **Comparison**
  - Comparison operators evaluate the relationship between two values and return a boolean. They include `==`, `!=`, `<`, `>`, `<=`, and `>=`. They form the building blocks of filteri…

### Data Types

- **Integers**
  - Integers (`int`) are whole numbers without a decimal point. They appear as counts, indices, IDs, and categorical encodings. Python integers have arbitrary precision, meaning they…
- **Floats**
  - Floats (`float`) represent real numbers with a decimal point. Most numerical data in analysis involves floats, including prices, measurements, and probabilities. Floating-point ar…
- **Booleans**
  - Booleans (`bool`) have two values: `True` and `False`. They are the result of comparison and logical operations and are used to control flow and filter data.

### Data Structures

- **Strings**
  - Strings (`str`) represent text data. Column names, categorical values, labels, and file paths are all strings. Python provides extensive string methods for cleaning, parsing, and…
- **Null Values**
  - Null values represent missing or undefined data within a dataset, signaling that a specific observation or entry is absent. In Python, this is typically represented by `None`, whi…
- **Lists**
  - Lists are ordered, mutable sequences that can hold elements of any type. They are one of the most used data structures in Python for storing collections of values. Typical uses in…
- **Tuples**
  - Tuples are ordered, immutable sequences. Unlike lists, their contents cannot be changed after creation. They are used to represent fixed collections of values, such as coordinate…
- **Sets**
  - Sets are unordered collections of unique values. They support mathematical set operations like union, intersection, and difference. They are useful for finding unique values, chec…
- **Dictionaries**
  - Dictionaries store key-value pairs and provide fast lookup by key. They are used extensively in Python for mapping labels to values, building frequency counts, and configuring fun…
- **Type Casting**
  - Type casting converts a value from one data type to another using built-in functions like `int()`, `float()`, `str()`, and `bool()`. It is frequently needed when data is loaded wi…
- **Working with Strings**
  - Python provides a rich set of string methods for manipulating text: `strip()`, `split()`, `replace()`, `upper()`, `lower()`, `startswith()`, `endswith()`, and many more. These met…

### Package Management

- **Logical**
  - Logical operators combine boolean expressions. Python uses `and`, `or`, and `not` for this purpose. They are used heavily in data filtering conditions, such as selecting rows wher…
- **Conditionals**
  - Conditionals execute different code paths based on whether a condition is true. Python uses `if`, `elif`, and `else` for this. Python 3.10 introduced `match/case`, a structural pa…
- **pip**
  - pip is Python's default package installer. It installs packages from the Python Package Index (PyPI) using `pip install package-name`. Libraries like NumPy, Pandas, Matplotlib, an…
- **virtualenv / venv**
  - `venv` is Python's built-in tool for creating isolated virtual environments. Each environment has its own Python interpreter and installed packages, preventing conflicts between p…
- **JupyterLab**
  - JupyterLab is the modern, full-featured successor to the classic Jupyter Notebook interface. It supports notebooks where code, output, and narrative text coexist in a single docum…
- **Google Colab**
  - Google Colab is a cloud-hosted Jupyter notebook environment from Google. It requires no local setup and provides free access to GPUs and TPUs, making it popular for machine learni…
- **VS Code**
  - Visual Studio Code is a lightweight, extensible code editor that supports Python development through extensions. With the Python and Jupyter extensions installed, VS Code supports…

### Packages for SQL

- **List Comprehensions**
  - List comprehensions provide a concise syntax for creating lists by applying an expression to each item in an iterable, optionally filtering with a condition. For example: `[x**2 f…
- **sqlite3**
  - `sqlite3` is Python's built-in library for working with SQLite databases. SQLite is a lightweight, file-based relational database that requires no server setup. It is commonly use…
- **DuckDB**
  - DuckDB is an in-process analytical database designed for fast SQL queries on large datasets stored as files or in memory. It can query CSV, Parquet, and Pandas DataFrames directly…
- **Series and DataFrame**
  - A Series is a one-dimensional labeled array, analogous to a single column in a spreadsheet. A DataFrame is a two-dimensional table of Series that share an index, analogous to a sp…
- **Filtering & Querying**
  - Filtering in Pandas selects rows that meet specified conditions. Boolean masks, the `.query()` method, and `.isin()` are common approaches. Multiple conditions can be combined wit…

### IDEs

- **conda**
  - conda is an open-source package and environment manager included with the Anaconda and Miniconda distributions. It manages both Python packages and non-Python dependencies, making…
- **uv**
  - uv is a Python package and project manager written in Rust. It handles dependency installation, virtual environments, Python version management, and project builds in a single too…

### Missing Values

- **Groupby & Aggregation**
  - `groupby()` splits a DataFrame into groups based on one or more columns, applies a function to each group, and combines the results. Common aggregation functions include `sum()`,…
- **Merging & Joining**
  - Pandas provides `merge()` and `join()` for combining DataFrames based on common columns or indices. Merge supports inner, left, right, and outer joins, mirroring SQL JOIN behavior…
- **Reshaping**
  - Reshaping transforms the structure of a DataFrame without changing its data. `pivot()` and `pivot_table()` convert long-format data to wide format. `melt()` does the reverse, conv…
- **isnull, isna**
  - `isnull()` and `isna()` are equivalent Pandas methods that return a boolean DataFrame or Series indicating which values are missing (NaN). They are the first step in assessing dat…

### File Formats

- **Excel**
  - Excel files (`.xlsx`, `.xls`) are loaded with `pd.read_excel()`, which supports selecting sheets, skipping rows, and reading specific columns. The `openpyxl` library is required f…
- **Parquet**
  - Parquet is a columnar file format optimized for analytical workloads. It stores data with type information, supports efficient compression, and reads much faster than CSV for larg…

### String Cleaning

- **scrapy**
  - Scrapy is a Python framework for large-scale web scraping. Unlike BeautifulSoup, which parses individual pages, Scrapy manages the full crawling workflow: following links, handlin…
- **re**
  - The `re` module provides regular expression support for pattern matching and text manipulation. It is used for extracting structured data from unstructured text, validating format…

### Outlier Detection

- **Dropping vs. Imputing**
  - When handling missing values, dropping removes rows or columns with `dropna()`, while imputing fills them with a substitute value using `fillna()` or `SimpleImputer` from Scikit-l…
- **Forward / Backward Fill**
  - Forward fill (`ffill`) propagates the last valid value forward to fill subsequent missing entries. Backward fill (`bfill`) does the reverse, filling from the next valid value. Bot…
- **IQR**
  - The Interquartile Range (IQR) is the difference between the 75th percentile (Q3) and 25th percentile (Q1) of a dataset. Outliers are commonly defined as values below Q1 − 1.5×IQR…
- **Z-score**
  - A Z-score measures how many standard deviations a value is from the mean. Values with a Z-score above 3 or below −3 are commonly flagged as outliers. Z-scores are calculated using…

### Data Type Conversion

- **strip, replace, split**
  - `strip()` removes leading and trailing whitespace from a string. `replace()` substitutes one substring with another. `split()` divides a string into a list based on a delimiter. T…
- **Pandas String Methods**
  - Pandas exposes string methods through the `.str` accessor on Series, allowing vectorized text operations on entire columns. Methods include `.str.strip()`, `.str.lower()`, `.str.c…
- **Casting Types**
  - Casting types in Pandas converts a column from one data type to another using `.astype()`. Common conversions include converting string columns to numeric with `pd.to_numeric()`,…
- **Parsing Dates**
  - Date columns loaded from CSV are typically read as strings and must be converted to datetime objects for time-based operations. `pd.to_datetime()` parses date strings in many form…
- **Encoding Categories**
  - Categorical encoding converts text category labels into numerical values that machine learning algorithms can process. Common approaches include label encoding (assigning each cat…

### Descriptive Statistics

- **Visual Inspection**
  - Visual inspection uses charts to identify outliers and anomalies that statistical thresholds might miss. Box plots show the IQR and flag points beyond the whiskers. Scatter plots…
- **Mean, Median, Mode**
  - Mean, median, and mode are measures of central tendency that describe the typical value in a distribution. Pandas computes these with `mean()`, `median()`, and `mode()` on Series…
- **Variance & Std. Deviation**
  - Variance measures the average squared deviation from the mean, and standard deviation is its square root in the original units. Both quantify how spread out data values are. Panda…

### Distribution Analysis

- **Correlation & Covariance**
  - Correlation measures the strength and direction of the linear relationship between two variables, scaled between −1 and +1. Covariance measures the same relationship but is not no…
- **Histogram**
  - A histogram groups numeric values into bins and shows the count or frequency of each bin as a bar. It is the primary tool for visualizing the distribution of a single variable: it…
- **Boxplot**
  - A box plot displays the five-number summary of a variable: minimum, Q1, median, Q3, and maximum. The box covers the IQR, a line marks the median, and whiskers extend to the data r…

### Relationship Analysis

- **Scatterplot**
  - A scatter plot displays two numeric variables as points on an x-y axis to reveal their relationship. It is used during EDA to detect correlations, clusters, and outliers. A trend…
- **Correlation Matrix**
  - A correlation matrix shows the pairwise correlation coefficients between all numeric columns in a dataset. It is computed with `df.corr()` and typically visualized as a heatmap us…
- **Cross-tabulation**
  - Cross-tabulation (crosstab) counts the frequency of combinations of values across two or more categorical variables. `pd.crosstab()` produces a table of frequencies or proportions…

## Needs a human look

- 1 archived items could not be placed

## Unplaced archived items

- Altair (`9vgD1Sd5B3iRMPLrfMG0C`): no matching graph node
