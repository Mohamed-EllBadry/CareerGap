# Power BI

**Track:** `power-bi`
**Type:** skill
**Source stats:** 131 content boxes, 84 content edges, 14 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction

Power BI is a business intelligence tool from Microsoft for connecting to data, transforming it, and building interactive reports and dashboards. It combines a desktop authoring app, a cloud service for publishing and sharing, and a mobile app for viewing rep…

  - [What is Power BI?](https://learn.microsoft.com/en-us/power-bi/fundamentals/power-bi-overview)
  - [Get started with Power BI Desktop](https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-getting-started)
  - [Training for Power BI](https://learn.microsoft.com/en-us/training/powerplatform/power-bi)
  - [Learn Power BI in Under 3 Hours](https://www.youtube.com/watch?v=I0vQ_VLZTWg)

- **Licensing Tiers**
  - Power BI is offered through a few licensing tiers: Free, Pro, Premium Per User, and Premium capacity, each unlocking a different set of features and limits. Free covers basic repo…
  - [Power BI Pricing](https://www.microsoft.com/en-us/power-platform/products/power-bi/pricing)
  - [Licenses and subscriptions for business users](https://learn.microsoft.com/en-us/power-bi/fundamentals/end-user-license)
- **Installing Power BI**
  - Installing Power BI Desktop involves downloading it from the Microsoft Store or the Power BI website and running the setup file; most users require no special configuration. The S…
  - [Download Microsoft Power BI Desktop](https://www.microsoft.com/en-us/download/details.aspx?id=58494)
  - [Install Power BI Desktop the RIGHT WAY!](https://www.youtube.com/watch?v=qIt2n46Qa7s)
- **Power BI Ecosystem**
  - The Power BI ecosystem is made up of three main components: Desktop for building reports, Service for publishing and collaborating in the cloud, and Mobile for viewing content on…
  - [What is Power BI?](https://learn.microsoft.com/en-us/power-bi/fundamentals/power-bi-overview)
  - [Introduction to Power BI ecosystem](https://www.youtube.com/watch?v=onL5sgfL24k)

## 2. Data Source Types

Power BI can connect to many kinds of data sources, grouped broadly into databases, files, APIs, web and open data, and cloud services. Each source type uses its own connector inside Power BI, with settings for authentication and query options specific to tha…

  - [Get data in Power BI Desktop](https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-data-sources?tabs=new-experience)
  - [How To Connect Data Sources In Power BI?](https://www.youtube.com/watch?v=ZDuQvyZ8stM)

- **Files**
  - Power BI can import data directly from files such as Excel workbooks, CSV files, text files, XML, JSON, and PDF tables. File-based sources are common for smaller or ad hoc dataset…
  - [Get data from files for Power BI](https://learn.microsoft.com/en-us/power-bi/connect-data/service-get-data-from-files)
  - [Get data from comma separated value (CSV) files](https://learn.microsoft.com/en-us/power-bi/connect-data/service-comma-separated-value-files)
  - [Import Excel workbooks into Power BI Desktop](https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-import-excel-workbooks)
- **Databases**
  - Power BI connects to relational and analytical databases such as SQL Server, PostgreSQL, MySQL, and Oracle through native connectors. These connectors typically support both impor…
  - [Refresh data from an on-premises SQL Server database](https://learn.microsoft.com/en-us/power-bi/connect-data/service-gateway-sql-tutorial)
  - [Connecting Power BI to SQL Databases: A Practical Guide for Data Analysts](https://dev.to/lawrence_murithi/connecting-power-bi-to-sql-databases-a-practical-guide-for-data-analysts-5745)
  - [ES Skip navigation databases powerbi Create Avatar image Microsoft Power BI | How to get data from SQL server?](https://www.youtube.com/watch?v=K690u_FkL4A)
- **Clouds**
  - Power BI includes connectors for cloud platforms such as Azure, Google services, Amazon Web Services, and Salesforce. These connectors handle the authentication and data structure…
  - [Azure and Power BI](https://learn.microsoft.com/en-us/power-bi/connect-data/service-azure-and-power-bi)
  - [Connectivity to other cloud providers](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/azure-best-practices/connectivity-to-other-providers)
  - [Connecting Power BI to Cloud Data Sources Tutorial](https://medium.com/microsoft-power-bi/connecting-power-bi-to-cloud-data-sources-tutorial-5af3e579d211)
  - +1 more
- **APIs**
  - Power BI can pull data from web APIs that return structured data, usually in JSON or XML format, using the web connector or custom M queries. This lets reports pull in live data f…
  - [How to Connect API to Power BI: Step-by-Step Guide 2026](https://blog.coupler.io/api-to-power-bi/)
  - [3 Ways to Connect API to Power BI with Pros & Cons 🔥3 Ways to Connect API to Power BI with Pros & Cons 🔥](https://www.youtube.com/watch?v=O5DiEDJAhgk)

## 3. Connection Modes

Connection mode determines how Power BI interacts with a data source: whether it copies the data into its own storage or queries the source live each time a report runs. The main modes are Import, DirectQuery, Dual Storage, and Direct Lake, each with differen…

  - [Connection Modes in Power BI](https://techcommunity.microsoft.com/blog/nonprofittechies/connection-modes-in-power-bi/4101152)
  - [Understanding Power BI Connection Types](https://www.useready.com/blog/understanding-power-bi-connection-types)
  - [How to Choose? Import vs DirectQuery vs Live Connection in Power BI](https://www.youtube.com/watch?v=ROLhrYkUQhc)

- **Import Mode**
  - Import mode loads a copy of the source data into Power BI's own compressed in-memory storage, called VertiPaq. Once imported, report visuals query this local copy, which makes int…
  - [Import Mode](https://learn.microsoft.com/en-us/power-bi/connect-data/service-dataset-modes-understand#import-mode)
  - [Import vs DirectQuery in Power BI](https://www.youtube.com/watch?v=tDIsCVB7mnI)
- **DirectQuery**
  - DirectQuery is a connection mode where Power BI sends queries directly to the source database each time a report visual is viewed or filtered, rather than storing a copy of the da…
  - [Use DirectQuery in Power BI Desktop](https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-use-directquery)
  - [DirectQuery in Power BI](https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-directquery-about)
  - [ES Skip navigation Search Create Avatar image Power BI Direct Query (Explained Visually)](https://www.youtube.com/watch?v=QR03oeguXF8)
- **Direct Lake**
  - Direct Lake is a storage mode built for Microsoft Fabric that reads data directly from files in a data lake without importing or duplicating it, while still delivering query speed…
  - [Direct Lake overview](https://learn.microsoft.com/en-us/fabric/fundamentals/direct-lake-overview)
  - [Tutorial: Create a Direct Lake semantic model and Power BI report](https://learn.microsoft.com/en-us/fabric/data-warehouse/tutorial-power-bi-report)
  - [Creating and editing Direct Lake semantic models](https://www.datazoe.blog/post/creating-and-editing-direct-lake-semantic-models)
  - +1 more
- **Dual Storage Mode**
  - Dual storage mode lets a table be configured to use both Import and DirectQuery, switching between them depending on the type of query Power BI needs to run. It is commonly used f…
  - [Table storage mode in Power BI semantic models](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-storage-mode)
  - [What is Dual Storage Mode in Power BI?](https://www.graphed.com/blog/what-is-dual-storage-mode-in-power-bi)
  - [Boost DAX Performance in Power BI with Dual Mode](https://www.youtube.com/watch?v=TgAXt1ifdhs)

## 4. Power Query

Power Query is the data transformation engine inside Power BI used to connect, shape, and clean data before it is loaded into the model. It provides a graphical interface for common operations like filtering rows, renaming columns, and merging tables, and it…

  - [What is Power Query?](https://learn.microsoft.com/en-us/power-query/power-query-what-is-power-query)
  - [How to use Power Query in Power BI](https://www.youtube.com/watch?v=gP-AxNi6uxo)
  - [Power Query Tutorial for Power BI Desktop](https://www.youtube.com/watch?v=i66yyAl5_Jc)

- **Applied Steps**
  - Applied Steps is the panel in Power Query that lists every transformation applied to a query, in the order they were performed. Each step can be renamed, edited, reordered, or del…
  - [Using the Applied Steps list](https://learn.microsoft.com/en-us/power-query/applied-steps)
  - [What are Applied Steps in Power BI?](https://www.graphed.com/blog/what-are-applied-steps-in-power-bi)
  - [Understanding Applied Steps in Power Query](https://www.youtube.com/watch?v=OlDfVnrmnLg)
- **Data Profiling**
  - Data profiling in Power Query shows statistics about a column's contents, such as the distribution of values, the percentage of errors, and the percentage of empty values. It help…
  - [Using the data profiling tools](https://learn.microsoft.com/en-us/power-query/data-profiling-tools)
  - [Unveiling Your Data’s Secrets: A Comprehensive Guide to Data Profiling in Power BI](https://medium.com/@dossieranalysis/unveiling-your-datas-secrets-a-comprehensive-guide-to-data-profiling-in-power-bi-5c44d092fa56)
  - [Data Profiling in Power BI](https://www.youtube.com/watch?v=pSCc_T7k328)

## 5. M Language Basics

M is the functional language used by Power Query to define data transformations. Every query is a sequence of steps expressed as M expressions, with each step referencing the result of the one before it. Learning its syntax, such as let and in blocks, lets us…

  - [Quick tour of the Power Query M formula language](https://learn.microsoft.com/en-us/powerquery-m/quick-tour-of-the-power-query-m-formula-language)
  - [Understanding Power Query M functions](https://learn.microsoft.com/en-us/powerquery-m/understanding-power-query-m-functions)
  - [Power query M language](https://www.youtube.com/playlist?list=PL2Wq16IU3XbmLZrb68YTFTamQnaFzZu-d)
  - [M Query Tutorial for Beginners](https://www.youtube.com/playlist?list=PL69uhGeC7jeMmekYE1K8eJ8JH_A4xI3HA)

- **Advanced Editor**
  - The Advanced Editor is a text view in Power Query that shows and lets users directly edit the full M code behind a query. It is used to write custom logic, fix errors that the int…
  - [Advanced Editor](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-query-overview#advanced-editor)
  - [Getting Started with the Power Query Advanced Editor & M CODE for Beginners](https://www.youtube.com/watch?v=gqPheAPEuH8)

## 6. Schema Design

Schema design is the process of deciding how tables in a data model relate to each other and how data is organized for reporting. Good schema design balances query performance, ease of writing DAX, and the ability of the model to scale as more data or relatio…

  - [Schemas and Data Modelling in Power BI](https://dev.to/karen_langat_299784e2c330/schemas-and-data-modelling-in-power-bi-3n3b)
  - [Schema Design Basics for Power BI](https://www.mssqltips.com/sqlservertip/11496/schema-design-basics-for-power-bi/)

- **Facts & Dimensions**
  - Fact tables hold measurable, numeric data such as sales amounts or transaction counts, usually at a fine level of detail with many rows. Dimension tables hold descriptive attribut…
  - [Dimensions and fact tables](https://exceltown.com/en/tutorials/power-bi/powerbi-com-and-power-bi-desktop/data-model-in-power-bi/dimensions-and-fact-tables-how-to-work-with-them-and-what-is-it/)
  - [Fact & Dimension tables in Power BI | Data Modelling](https://www.youtube.com/watch?v=PMSN7evZFFE)
- **Star vs Snowflake Schema**
  - A star schema connects a central fact table directly to each dimension table, keeping dimensions flat and denormalized. A snowflake schema instead breaks dimensions into further r…
  - [Understand star schema and the importance for Power BI](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema)
  - [Power BI Data Modeling: Star vs Snowflake Schema](https://www.hexstream.com/tech-corner/power-bi-data-modeling-star-vs-snowflake-schema)
  - [Why Power BI loves a Star Schema](https://www.youtube.com/watch?v=vZndrBBPiQc)
  - +1 more
- **Granularity**
  - Granularity refers to the level of detail represented by each row in a fact table, such as one row per transaction versus one row per day. Choosing the right granularity affects b…
  - [What is Granularity in Power BI?](https://www.graphed.com/blog/what-is-granularity-in-power-bi)
  - [What is Data Granularity? | BI For Beginners](https://www.youtube.com/watch?v=hiSHHTcA8Os)

## 7. Relationships

Relationships connect tables in the data model, defining how filtering on one table affects another. Power BI infers relationships based on matching column names when possible, but they can also be set manually with the specific keys and direction chosen by t…

  - [Create and manage relationships in Power BI Desktop](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-create-and-manage-relationships)
  - [Model relationships in Power BI Desktop](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-relationships-understand)
  - [How to Create and Manage Relationships in Power BI](https://www.youtube.com/watch?v=sW5LoDA1ssM)

- **Relationships and Cardinality**
  - Cardinality describes the relationship between the number of matching rows on each side of a relationship, such as one-to-many, many-to-many, or one-to-one. Power BI needs to know…
  - [Understanding Cardinality of Relationships in Power BI](https://www.edureka.co/blog/cardinality-in-power-bi/)
  - [Data Model Design || Relationships Cardinality in POWER BI](https://www.youtube.com/watch?v=4IwfJq8XYBw)
- **Cross Filter Direction**
  - Cross filter direction determines whether filtering flows only from the one side to the many side of a relationship, or in both directions. Single direction is the default and usu…
  - [Enable bidirectional cross-filtering for DirectQuery in Power BI Desktop](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-bidirectional-filtering)
  - [What Is Cross Filter Direction Power BI?](https://www.coursera.org/articles/cross-filter-direction-power-bi)
  - [Cross Filter direction in Power BI desktop](https://www.youtube.com/watch?v=30OrlrKbXsw)

## 8. Model Objects

Model objects refer to the different building blocks that make up a Power BI data model: tables, columns, calculated columns and tables, measures, hierarchies, and aggregations. Each object type serves a different purpose, from storing raw data to defining ca…

  - [Exploring the SEMANTIC MODEL in Power BI](https://www.youtube.com/watch?v=LIbPQfACfKY)

- **Calculated Tables & Columns**
  - Calculated tables and columns are new tables or columns created using DAX formulas rather than loaded directly from a data source. They are computed at data refresh time and store…
  - [Create calculated tables in Power BI Desktop](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-calculated-tables)
  - [Create calculated columns in Power BI Desktop](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-calculated-columns)
  - [Measures vs. calculated columns in DAX and Power BI](https://www.youtube.com/watch?v=ePPi1LLX0sA)
  - +1 more
- **Hierarchies**
  - A hierarchy in the data model groups related columns into a drill path, such as Year, Quarter, Month, and Day, so users can navigate from a summary level down to detail in a singl…
  - [Get started with hierarchies in Power BI scorecards](https://learn.microsoft.com/en-us/power-bi/create-reports/service-goals-get-started-hierarchies)
  - [Creating hierarchies in Power BI](https://help.zebrabi.com/kb/power-bi/hierarchies/)
  - [ES Skip navigation Search Create Avatar image Easily Create Hierarchies in Power BI Desktop](https://www.youtube.com/watch?v=1Y0T_KkeWyQ)
- **Aggregations**
  - Aggregations in Power BI store pre-summarized versions of a large, detailed table, allowing queries at high summary levels to hit the smaller aggregated table instead of the full…
  - [User-defined aggregations](https://learn.microsoft.com/en-us/power-bi/transform-model/aggregations-advanced)
  - [Power BI Aggregations - The Ultimate Guide!](https://datamozart.substack.com/p/power-bi-aggregations-the-ultimate)
  - [The How and Why of Power BI Aggregations](https://www.youtube.com/watch?v=EhGF372t0sU)

## 9. Model Optimization

Model optimization covers techniques to reduce a data model's size and improve its query speed, such as removing unused columns, choosing efficient data types, and reducing cardinality where possible. Since Power BI's in-memory engine compresses data based on…

  - [Optimization guide for Power BI](https://learn.microsoft.com/en-us/power-bi/guidance/power-bi-optimization)
  - [10 Steps to Optimize Your Data Model in Power BI](https://www.youtube.com/watch?v=MGkCCbK86qw)

- **Performance Analyzer**
  - Performance Analyzer is a built-in Power BI Desktop tool that records how long each visual takes to render, broken down by DAX query time, visual display time, and other processin…
  - [Use Performance Analyzer to examine report performance](https://learn.microsoft.com/en-us/power-bi/create-reports/performance-analyzer)
  - [Advanced Power BI Performance Analyser by SmartPowerBI](https://smartpowerbi.co.uk/2021/10/12/advanced-power-bi-performance-analyser-by-smartpowerbi/)
  - [Use PERFORMANCE ANALYZER to look for bottlenecks](https://www.youtube.com/watch?v=VFcDCls0la4)

## 10. Fundamentals

DAX fundamentals cover the basic building blocks needed to write formulas in Power BI: syntax, function categories, and the difference between columns and measures. Getting these basics solid is necessary before tackling more advanced concepts like context an…

  - [Learn DAX basics in Power BI Desktop](https://learn.microsoft.com/en-gb/power-bi/transform-model/desktop-quickstart-learn-dax-basics)
  - [DAX overview](https://learn.microsoft.com/en-us/dax/dax-overview)
  - [The DAX language](https://dax.guide/)
  - [Power BI DAX Tutorial for Beginners (2025): Master DAX in ONE Course!](https://www.youtube.com/watch?v=b0yWfnb2Vbw)

- **DAX vs. M Language**
  - DAX and M serve different purposes in Power BI: M transforms and shapes data before it is loaded into the model, while DAX calculates values within the model itself, used for meas…
  - [Power Query M vs DAX: Getting the Best of Both](https://powerpartners.pro/en/power-query-vs-dax/)
  - [DAX vs M Language in Power BI:](https://www.youtube.com/watch?v=UuMX_RAIZXE)
- **DAX Syntax**
  - DAX syntax follows a formula structure similar to Excel, starting with a name and an equals sign, followed by functions and references to columns or tables written in a specific n…
  - [DAX syntax](https://learn.microsoft.com/en-us/dax/dax-syntax-reference)
  - [Learn DAX Fundamentals in 10 Minutes | Step-by-Step Guide](https://www.youtube.com/watch?v=-QOtL_LOc40)
- **Columns vs Measures**
  - Calculated columns compute a value for every row in a table and store the result physically in the model, while measures calculate a value on the fly based on the current filter c…
  - [Measures vs Calculated Columns in DAX and Power BI](https://endjin.com/blog/measures-vs-calculated-columns-in-dax)
  - [Calculated Columns and Measures in DAX](https://www.sqlbi.com/articles/calculated-columns-and-measures-in-dax/)
  - [Measures vs. calculated columns in DAX and Power BI](https://www.youtube.com/watch?v=ePPi1LLX0sA)
- **Variables in DAX**
  - Variables in DAX, defined with VAR and used with RETURN, let a formula store an intermediate result and reuse it later in the same expression instead of recalculating it. This imp…
  - [Use variables to improve your DAX formulas](https://learn.microsoft.com/en-us/dax/best-practices/dax-variables)
  - [DAX 101: Variables in DAX](https://www.sqlbi.com/articles/variables-in-dax/)
  - [Variables in DAX](https://www.youtube.com/watch?v=JG8ngbSe5WU)

## 11. Context and Filtering

Context and filtering describes how DAX determines which rows are considered when evaluating a formula, based on filters applied by slicers, visuals, and the formula itself. Getting consistent results in DAX depends on correctly understanding what context a m…

- **Row vs Filter Context**
  - Row context is the context that exists when a formula evaluates one row at a time, such as inside a calculated column or an iterator function, while filter context is the set of f…
  - [Row Context and Filter Context in DAX](https://www.sqlbi.com/articles/row-context-and-filter-context-in-dax/)
  - [Mastering the DAX: Row Context vs Filter Context](https://medium.com/@ashisharora2204/mastering-the-dax-row-context-vs-filter-context-part-2-670ccdf14b09)
  - [Row Context vs Filter Context in Power BI | BI Tricks](https://www.youtube.com/watch?v=eWJ9S7jUDjQ)
- **Time Intelligence** `(layout)`
  - Time intelligence functions in DAX, such as DATEADD, SAMEPERIODLASTYEAR, and TOTALYTD, handle calculations that compare or accumulate values across time periods. They rely on havi…
  - [Time intelligence functions in DAX](https://learn.microsoft.com/en-us/dax/time-intelligence-functions-dax)
  - [Time Intelligence Functions](https://dax.guide/functions/time-intelligence/)
  - [Power BI DAX Time Intelligence](https://www.youtube.com/playlist?list=PLzN99cpDw6oCrTUbV7qlHlea1Yz2Z1rR9)
- **CALCULATE Function**
  - CALCULATE is the function in DAX that modifies the filter context under which an expression is evaluated, by adding, removing, or replacing filters. It underlies most non-trivial…
  - [CALCULATE Function](https://learn.microsoft.com/en-us/dax/calculate-function-dax)
  - [DAX CALCULATE Function Made Easy to Understand](https://www.youtube.com/watch?v=40xO1MD_CCs)
  - [Power BI DAX: How to Use the CALCULATE Function](https://www.youtube.com/watch?v=T_hFMQdqhzY)
- **Context Transition**
  - Context transition happens when CALCULATE turns the current row context into an equivalent filter context, which occurs whenever CALCULATE is used inside a row context, such as wi…
  - [Context transition in DAX explained visually](https://www.sqlbi.com/articles/context-transition-in-dax-explained-visually/)
  - [DAX 101: Understanding context transition in DAX](https://www.sqlbi.com/articles/understanding-context-transition-in-dax/)
  - [Understanding context transition](https://www.youtube.com/watch?v=lMuDz6ViU1w)

## 12. Advanced DAX

Advanced DAX covers techniques beyond the core functions, such as quick measures, field parameters, visual calculations, and calculation groups, which solve more specialized reporting problems. These features often exist to reduce the amount of manual DAX nee…

  - [20 Advanced DAX Secrets For Supercharging Data Models Like A Pro](https://www.sigmacomputing.com/blog/advanced-data-analysis-expressions-dax)
  - [Deep dive into advanced DAX and semantic model concepts](https://www.sqlbi.com/deepdive/)
  - [Advanced DAX Tutorial](https://www.youtube.com/playlist?list=PLJH3IJAeLguKvY8Ll6tqBSHTH2MDI3CrI)

- **Quick Measures**
  - Quick measures are pre-built DAX calculations generated automatically through a dialog interface, covering common patterns like running totals, year-over-year change, or weighted…
  - [Use quick measures for common calculations](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-quick-measures)
  - [Get started with DAX using QUICK MEASURES in Power BI](https://www.youtube.com/watch?v=pEgOdBkWv4k)
- **Bar & Column Charts** `(layout)`
  - Bar and column charts represent values as horizontal or vertical bars, sized proportionally to the value they represent, making them well suited for comparing values across catego…
  - [Create and use column charts in Power BI](https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-column-charts?tabs=powerbi-desktop)
  - [Power BI Stacked Column Charts: A Full Guide](https://zoomcharts.com/en/microsoft-power-bi-custom-visuals/blog/power-bi-stacked-column-charts-a-full-guide)
  - [Power BI Bar Charts: From A - Z in 1 Hour | Step by Step Tutorial](https://www.youtube.com/watch?v=Z8D60cn-ecE)
  - +1 more
- **Field Parameters**
  - Field parameters let report users switch which field or measure a visual displays through a slicer, without needing a separate visual for each option. They are implemented as a sp…
  - [Use field parameters to let report readers change visuals](https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-field-parameters)
  - [Fields parameters in Power BI](https://www.sqlbi.com/articles/fields-parameters-in-power-bi/)
  - [Power BI Field Parameters - Why & how to use them?](https://www.youtube.com/watch?v=IR62y8Q_k-o)
- **Visual Calculations**
  - Visual calculations are a newer type of DAX calculation defined directly on a visual rather than in the model, evaluated on the data already aggregated and displayed in that visua…
  - [Visual calculations](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-visual-calculations-overview)
  - [DAX REVOLUTION!? Visual Calculations in Power BI](https://www.youtube.com/watch?v=ZWooHoshXv4)
- **Calculation Groups**
  - Calculation groups let a set of DAX logic, such as time intelligence patterns, be applied to any measure without duplicating that logic per measure. Instead of writing separate ye…
- **DAX Performance**
  - DAX performance concerns how efficiently a formula executes, influenced by factors like the choice between iterators and aggregations, the size of tables being filtered, and how C…
  - [Advanced DAX: Performance Optimization & Memory Considerations](https://medium.com/@briankimanzi28/advanced-dax-performance-optimization-memory-considerations-fa2195dc8c32)
  - [DAX Performance Optimization](https://www.youtube.com/watch?v=MGkCCbK86qw&list=PLPh0ysvJE3dgJDL2dByQ-qYAmAJ_XgSCI&pp=0gcJCfMCOCosWNin)
  - [Boost DAX Performance in Power BI with Dual Mode](https://www.youtube.com/watch?v=TgAXt1ifdhs)

## 13. Visualization Basics

Visualization basics cover the standard chart types available in Power BI and how to choose the right one for a given kind of data or comparison. Each chart type suits certain scenarios better than others, such as bar charts for category comparisons or line c…

  - [Visualizations overview in Power BI](https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualizations-overview)
  - [Power BI - Visualization Charts](https://www.tutorialspoint.com/power_bi/power_bi_visualization_charts.htm)
  - [Popular Visualizations in Power BI | Microsoft Power BI for Beginners](https://www.youtube.com/watch?v=3NV5Jtbhfcw)
  - [Power BI Bro: Data Visualization Tutorials!](https://www.youtube.com/playlist?list=PLTmfDr_N69qRgqEmJYIlKJDfnUnwvayXS)

- **Design Principles**
  - Design principles in Power BI cover general practices for making reports clear and effective, such as using consistent color schemes, avoiding chart clutter, and prioritizing the…
  - [Tips for designing a great Power BI dashboard](https://learn.microsoft.com/en-us/power-bi/create-reports/service-dashboards-design-tips)
  - [10 Essential Data Visualization Design Principles for Clearer Insights](https://www.tenscope.com/post/data-visualization-design-principles-for-clarity)
  - [Power BI for Beginners: Video #3 - Report Design Principles](https://www.youtube.com/watch?v=E-dlpelYJWo)
- **Matrix & Table Visuals** `(layout)`
  - Table visuals display data in rows and columns similar to a spreadsheet, while matrix visuals add the ability to group rows and columns into a pivot-table style structure with exp…
  - [Create a matrix visual in Power BI](https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-matrix-visual)
  - [Create and format table visualizations in Power BI](https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-tables?tabs=powerbi-desktop)
  - [Ultimate Guide to MATRIX Tables in Power BI](https://www.youtube.com/watch?v=qphVQdI5rQs)
  - +1 more
- **Accessibility**
  - Accessibility in Power BI covers making reports usable for people with visual, motor, or cognitive impairments, including features like keyboard navigation, screen reader support,…
  - [Overview of accessibility in Power BI](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-accessibility-overview)
  - [Design Power BI reports for accessibility](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-accessibility-creating-reports)
  - [Power BI Report Design for Maximum Accessibility](https://www.youtube.com/watch?v=gNCTjoCu6k4)
- **Maps** `(layout)`
  - Map visuals plot data geographically, using either points on a map for specific locations or shaded regions for values tied to areas like states or countries. Power BI supports a…
  - [Map visualizations in Power BI](https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-map-visualizations-overview)
  - [A deep dive into map visualisations in Power BI](https://medium.com/digital-and-innovation-at-british-red-cross/a-deep-dive-into-map-visualisations-in-power-bi-1e57c5a3e701)
  - [Power BI MAP Visualization: Must-Know PBI MasterClass!!!](https://www.youtube.com/watch?v=LFMn3wnruNc)

## 14. Formatting & Filtering

Formatting and filtering covers the set of features used to control how a report looks and what data it displays, including themes, conditional formatting, sorting, and slicers. These tools shape both the visual presentation and the interactivity available to…

- **Formatting & Themes**
  - Formatting and themes control the visual appearance of a report, including colors, fonts, and visual styling, either set individually per visual or applied consistently across a w…
  - [Use report themes in Power BI](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-report-themes)
  - [Create custom report themes in Power BI Desktop](https://learn.microsoft.com/en-us/power-bi/create-reports/report-themes-create-custom)
  - [Themes in Power BI](https://www.youtube.com/watch?v=C_K0H9Kv2k8)
  - +1 more
- **Bookmarks** `(layout)`
  - Bookmarks capture the current state of a report page, including filters, slicer selections, and visual visibility, so that state can be restored later with a single click. They ar…
  - [Create report bookmarks in Power BI to share insights and build stories](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-bookmarks)
  - [Power BI Bookmarks](https://iterationinsights.com/article/power-bi-bookmarks/)
  - [5 WAYS to use BOOKMARKS in Power BI](https://www.youtube.com/watch?v=_HTF7Ph7Eqc)
- **Conditional Formatting**
  - Conditional formatting changes the appearance of values in a visual, such as cell background color in a table, based on rules tied to the underlying data. It is commonly used to h…
  - [Apply conditional formatting in tables and matrices](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-conditional-table-formatting)
  - [Conditional formatting in Power BI visuals](https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-conditional-formatting)
  - [How to use Conditional Formatting in Power BI](https://www.youtube.com/watch?v=m0h3Ghl6mgY)
- **Sorting Data**
  - Sorting controls the order in which categories or rows appear within a visual, whether alphabetically, by value, or by a custom sort order defined through a separate sort-by colum…
  - [Change how a chart is sorted in a Power BI report](https://learn.microsoft.com/en-us/power-bi/explore-reports/end-user-change-sort)
  - [Sort one column by another column in Power BI](http://learn.microsoft.com/en-us/power-bi/create-reports/desktop-sort-by-column)
  - [Custom Sorting in 3 Easy Steps!](https://www.youtube.com/watch?v=4xapOrfLvbg)
- **Slicers and Filters**
  - Slicers are visual controls placed directly on a report page that let viewers filter the data interactively, such as choosing a specific year or category. Filters serve a similar…
  - [https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-slicers?tabs=powerbi-desktop](https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-slicers?tabs=powerbi-desktop)
  - [Power BI Slicers vs. Filters: The Difference and When to Use Them](https://www.phdata.io/blog/slicers-vs-filters-power-bi/)
  - [Power BI Slicers - A Step-by-Step Tutorial](https://www.youtube.com/watch?v=kQ-yUKE_KHE)

## 15. Advanced Visuals

Advanced visuals are analytical tools that go beyond standard charts, including the decomposition tree, key influencers, small multiples, and the Q&A visual, each aimed at deeper exploration of the data rather than simple presentation. They are often used for…

- **Decomposition Tree**
  - The decomposition tree is a visual that lets users break down a total into its contributing parts across multiple dimensions, choosing which dimension to expand at each step or le…
  - [Create and view decomposition tree visuals in Power BI](https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-decomposition-tree)
  - [Tutorial: Create a decomposition tree with a Power BI sample](https://learn.microsoft.com/en-us/power-bi/create-reports/sample-tutorial-decomp-tree)
  - [Use the Power BI Decomposition Tree to Explore and Analyze Your Data](https://www.youtube.com/watch?v=5_wN-kUIcGs)
- **Key Influencers**
  - The key influencers visual analyzes what factors are most strongly associated with a change in a chosen metric, using a statistical model behind the scenes to identify contributin…
  - [Create key influencers visualizations](https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-influencers?tabs=powerbi-desktop)
  - [Key Influencers in Power BI](https://medium.com/@f.jtundeadedipe/key-influencers-in-power-bi-c92baf696d16)
  - [Find Hidden Insights Fast with Power BI Key Influencers Visual](https://www.youtube.com/watch?v=jTB3ror4QF8)
- **Small Multiples**
  - Small multiples splits a single visual into a grid of smaller versions, one per category, all sharing the same axis scale for easy comparison. This lets users compare a trend or p…
  - [Create small multiples in Power BI](https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-small-multiples)
  - [Creating Small Multiples in Power BI](https://www.thedataschool.co.uk/holly-jones/creating-small-multiples-in-power-bi/)
  - [SMALL MULTIPLES in Power BI | All you need to know!](https://www.youtube.com/watch?v=fYogZa7xOa8)
- **Q&A Visual**
  - The Q&A visual lets report viewers type a question in natural language and get an automatically generated chart in response, using Power BI's natural language query engine. It rel…
  - [Create a Q&A visual in a report in Power BI](https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-q-and-a?tabs=powerbi-desktop)
  - [Use Power BI Q&A in a report to explore your data and create visuals](https://learn.microsoft.com/en-us/power-bi/natural-language/power-bi-tutorial-q-and-a)
  - [Q&A Visual Full Tutorial](https://www.youtube.com/watch?v=2YT5X3-nfMA)

## 16. Interactivity

Interactivity refers to the features that let report viewers explore data dynamically rather than viewing a static image, including cross-filtering between visuals, drill-through, bookmarks, and buttons. These features turn a report into a tool for investigat…

  - [Change how visuals interact in a Power BI report](https://learn.microsoft.com/en-us/power-bi/create-reports/service-reports-visual-interactions?tabs=powerbi-desktop)

- **Explore Feature** `(layout)`
  - The Explore feature lets report viewers open a visual into a larger, dedicated analysis view where they can add or remove fields, change the visual type, and dig deeper without ed…
  - [Use Explore (preview) in the Power BI service](https://learn.microsoft.com/en-us/power-bi/explore-reports/explore-data-service)
- **Custom Tooltips** `(layout)`
  - Custom tooltips replace the default hover text on a visual with a separate report page designed specifically to show extra detail, such as a small chart or additional metrics. The…
  - [Visual tooltips in Power BI](https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-visual-tooltips?tabs=powerbi-desktop)
  - [Create report tooltips in Power BI](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-tooltips)
  - [How to create Tooltip Pages in Power BI - Easy Tutorial](https://www.youtube.com/watch?v=npaQ42K1sTs)
  - +1 more

## 17. Publishing and Sharing

Publishing and sharing covers the process of moving a report from Power BI Desktop into the cloud service and making it available to others. This includes choosing a workspace to publish to, setting permissions, and deciding whether to share individual report…

- **Workspaces**
  - Workspaces are containers in the Power BI Service that hold related reports, dashboards, datasets, and dataflows, typically organized around a team or project. Access to a workspa…
  - [Workspaces in Power BI](https://learn.microsoft.com/en-us/power-bi/collaborate-share/service-new-workspaces)
  - [Power BI Workspaces Explained:](https://www.youtube.com/watch?v=1fS8MvcaBGE)
- **Dashboards vs Reports**
  - A report in Power BI is a multi-page collection of interactive visuals connected to a single dataset, while a dashboard is a single page of pinned tiles that can pull from multipl…
  - [Introduction to dashboards for Power BI designers](https://learn.microsoft.com/en-us/power-bi/create-reports/service-dashboards)
  - [https://www.catchr.io/university/power-bi-lessons/dashboard-vs-report](https://www.catchr.io/university/power-bi-lessons/dashboard-vs-report)
  - [POWER BI Dashboard vs Report](https://www.youtube.com/watch?v=fqKheazewbo)
- **Paginated Reports (RDL)**
  - Paginated reports are print-ready, pixel-perfect reports built with Report Builder and defined in RDL format, designed to render consistently across page sizes for printing or PDF…
  - [What are paginated reports in Power BI?](https://learn.microsoft.com/en-us/power-bi/paginated-reports/paginated-reports-report-builder-power-bi)
  - [Create a paginated report from a Power BI report or dataset](https://learn.microsoft.com/en-us/power-bi/paginated-reports/paginated-reports-download-rdl)
  - [How to Publish and Migrate RDL Files](https://www.youtube.com/watch?v=58rLq8MF2mc)
- **Publishing Reports**
  - Publishing a report uploads it from Power BI Desktop to a chosen workspace in the Service, making the report and its underlying dataset available in the cloud. Once published, the…
  - [Share and collaborate on Power BI reports and dashboards](https://learn.microsoft.com/en-us/power-bi/collaborate-share/service-share-dashboards)
  - [Publish semantic models and reports from Power BI Desktop](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-upload-desktop-files)
  - [How to Publish Report to Power BI Service](https://www.youtube.com/watch?v=_3YAB6dNQ18)
  - +1 more
- **Sharing & Permissions**
  - Sharing and permissions control who can view or edit Power BI content, managed through workspace roles, direct sharing links, and row-level security for data-specific restrictions…
  - [Share and collaborate on Power BI reports and dashboards](https://learn.microsoft.com/en-us/power-bi/collaborate-share/service-share-dashboards)
  - [Request or grant access to shared dashboards or reports](https://learn.microsoft.com/en-us/power-bi/collaborate-share/service-request-access)
  - [BEGINNERS GUIDE to SHARING REPORTS in Power BI](https://www.youtube.com/watch?v=d2b2btjoMhQ)
- **Apps**
  - Apps in Power BI package a workspace's reports and dashboards into a single, polished experience for end users to consume, without giving them access to the underlying workspace i…
  - [Apps in Power BI](https://learn.microsoft.com/en-us/power-bi/explore-reports/end-user-apps)
  - [Power BI Apps: Everything You Need to Know](https://thereportinghub.com/power-bi/power-bi-apps)
  - [How to Create an app in Power BI service](https://www.youtube.com/watch?v=ZhOOUi3PPMM)

## 18. Collaboration

Collaboration features in Power BI Service support teams working together on the same content, including commenting on reports, sharing within workspaces, and coordinating through Microsoft Teams integration. These features are aimed at making Power BI usable…

- **Subscriptions and Alerts**
  - Subscriptions send scheduled snapshots of a report or dashboard by email, while alerts notify a user when a specific metric on a dashboard tile crosses a threshold they define. Bo…
  - [Email subscriptions for reports and dashboards](https://learn.microsoft.com/en-us/power-bi/collaborate-share/end-user-subscribe?tabs=creator)
  - [Data alerts in the Power BI service](https://learn.microsoft.com/en-us/power-bi/create-reports/service-set-data-alerts)
  - [Power BI Dynamic Subscriptions - The New Way!](https://www.youtube.com/watch?v=J0CAiFQh7oo)
  - +1 more

## 19. Data & Infrastructure

Data and infrastructure covers the backend components that support Power BI's data connectivity and refresh, including gateways, refresh scheduling, and datasets or dataflows. These pieces operate behind the scenes to keep published reports connected to their…

- **On-premises Data Gateway**
  - The on-premises data gateway is software installed on a local machine that lets the Power BI Service securely connect to data sources that live inside a private network, such as a…
  - [What is an on-premises data gateway?](https://learn.microsoft.com/en-us/power-bi/connect-data/service-gateway-onprem)
  - [How to configure Gateway Connection in Power BI Service](https://www.youtube.com/watch?v=i4OALAQ7qz4)
- **Refresh & Change Detection**
  - Refresh settings determine how often a dataset in the Service pulls updated data from its source, on a schedule or triggered manually. Change detection is a feature that checks a…
  - [Automatic page refresh in Power BI](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-automatic-page-refresh)
  - [Auto Page Refresh in Power BI – Everything you need to know!](https://data-mozart.com/auto-page-refresh-in-power-bi-everything-you-need-to-know/)
  - [Power BI Incremental Refresh - Understanding Detect Data Changes](https://www.youtube.com/watch?v=JsJWBr1_ktQ)
  - +1 more

## 20. Access Control

Access control covers the mechanisms that determine who can see or interact with specific data and content in Power BI, spanning row-level security, object-level security, and workspace roles. It works at multiple levels, from restricting entire reports to fi…

- **Row-Level Security**
  - Row-level security restricts which rows of data a user can see within a report, based on rules defined in the data model and tied to the user's identity. Roles are set up in Power…
- **Object-Level Security**
  - Object-level security restricts access to entire tables or columns in the data model, hiding them completely from certain users rather than just filtering rows. It is used when sp…
- **Workspace Roles**
  - Workspace roles define what a user can do within a specific workspace, ranging from admin, with full control, down to viewer, with read-only access. These roles determine actions…

## 21. Governance

Governance in Power BI covers the policies and processes an organization puts in place to manage data quality, security, and consistency across all Power BI content, including standards for certified datasets, sensitivity labeling, and monitoring usage. It be…

- **Tenant Settings**
  - Tenant settings are organization-wide configuration options managed by Power BI administrators, controlling things like whether users can share content externally, use certain fea…
- **Audit Logs**
  - Audit logs record user activity across the Power BI tenant, such as who viewed, edited, or shared specific content and when. Administrators use these logs to investigate security…
- **Certified Datasets**
  - Certified datasets are datasets that have been reviewed and approved by a designated authority within an organization, marked with a badge that signals to other users that the dat…
- **Sensitivity Labels**
  - Sensitivity labels classify Power BI content, such as reports or datasets, according to its confidentiality level, using the same labeling system as Microsoft Purview across other…
- **Data Loss Prevention**
  - Data loss prevention policies scan Power BI content for sensitive information, such as credit card numbers or personal data, and can flag or block reports that expose it inappropr…

## 22. Workflow & Lifecycle

Workflow and lifecycle covers the processes used to manage Power BI content as it moves from development to production, including automation through Power Automate and structured promotion through deployment pipelines. These practices bring more discipline to…

- **Power Automate**
  - Power Automate integrates with Power BI to trigger automated workflows based on events in a report, such as a button click that kicks off an approval process or sends a notificati…
- **Deployment Pipelines**
  - Deployment pipelines let teams manage separate development, test, and production environments for their Power BI content, promoting reports and datasets through each stage in a co…

## 23. Integrations

Integrations cover the ways Power BI connects with other tools and platforms beyond its own ecosystem, including Excel, Python and R, Microsoft Fabric, Power BI Embedded, and the REST API. These integrations extend what Power BI can do or let its content be u…

- **Power BI Embedded**
  - Power BI Embedded lets developers embed Power BI reports and dashboards into their own applications or websites, using a dedicated Azure capacity rather than requiring end users t…
- **REST API**
  - The Power BI REST API lets developers interact with Power BI programmatically, covering tasks like refreshing a dataset, managing workspace content, or embedding reports, without…
- **Power BI with Excel**
  - Power BI integrates with Excel in a couple of directions: Excel workbooks can connect to a Power BI dataset to analyze it using PivotTables, and Power BI reports can be exported t…
- **Python & R**
  - Power BI supports using Python and R scripts both inside Power Query for data transformation and as visuals for custom charts not available in the standard visual gallery. This re…
- **Microsoft Fabric**
  - Microsoft Fabric is Microsoft's unified data platform that brings together data engineering, data warehousing, and data science alongside Power BI, all built on a shared storage l…

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Connecting to Data

- **Desktop**
  - Power BI Desktop is the free Windows application used to connect to data sources, transform data with Power Query, build the data model, write DAX measures, and design report page…
- **Service**
  - Power BI Service is the cloud-based platform, accessed through a browser, where published reports live. It handles workspaces, sharing, scheduled refresh, dashboards, and collabor…

### Other side boxes

- **Mobile**
  - Power BI Mobile is the app for iOS and Android that lets users view reports and dashboards on their phone or tablet. It supports touch-optimized layouts, offline caching of recent…
- **Line & Area Charts**
  - Line charts connect data points with a continuous line, making them the standard choice for showing trends over a continuous axis like time. Area charts are a variation that fills…
- **Pie & Donut Charts**
  - Pie and donut charts show how a total is divided into parts, with each slice sized proportionally to its share of the whole. They are best used with only a handful of categories,…
- **Scatter & Bubble Charts**
  - Scatter charts plot two numeric values against each other on separate axes, revealing relationships or clusters between the two variables. Bubble charts extend this by adding a th…
- **Combination Charts**
  - Combination charts overlay two different visual types, most commonly a column chart and a line chart, sharing the same category axis but often using separate value axes. They are…
- **Gauges, Cards, & KPIs**
  - Gauges, cards, and KPI visuals display a single value prominently, often compared against a target or goal. Cards show one number plainly, gauges represent it on a dial with a tar…
- **Custom Visuals**
  - Custom visuals are chart types built by Microsoft or third parties beyond the default set included in Power BI, imported from the AppSource marketplace or a local file. They exten…

### Column & Value Transforms.

- **Data Types & Casting**
  - Setting data types in Power Query tells Power BI how to interpret each column, such as whole number, decimal, date, or text. Correct typing affects both storage size and what oper…
- **Removing Duplicates**
  - Removing duplicates in Power Query eliminates rows that repeat identical values across selected columns, keeping the dataset clean for accurate counts and aggregations. This is do…
- **Handling Errors**
  - Power Query flags rows where a transformation fails, such as a text value that cannot convert to a number, and marks them as errors rather than stopping the whole query. These err…
- **Changing Text**
  - Power Query includes text transformation functions for tasks like changing case, trimming whitespace, extracting substrings, and replacing characters within a column. These operat…
- **Changing Numbers**
  - Numeric transformations in Power Query cover operations like rounding, changing sign, calculating percentages, and applying arithmetic between columns. These are used to standardi…
- **Changing Dates**
  - Date transformations in Power Query let users extract parts of a date, such as year, month, or day of week, and calculate differences between dates. This is useful for building ti…
- **Conditional Columns**
  - Conditional columns let a user create a new column based on if-then-else logic applied to existing columns, without writing M code by hand. The interface lets you define multiple…

### Table Operations

- **Custom Columns**
  - Custom columns are new columns created in Power Query using a formula written in the M language, giving more flexibility than the conditional column builder. They allow calculatio…
- **Splitting Columns**
  - Splitting columns divides a single column into multiple columns, based on a delimiter, a fixed number of characters, or by position. This is useful for cases like separating a ful…
- **Joins**
  - Joins in Power Query, called merges, combine two tables side by side based on matching values in one or more key columns. Users choose a join type such as inner, left outer, right…

### Query Performance

- **Appending Tables**
  - Appending tables stacks two or more tables with matching columns on top of each other, combining their rows into a single table. It works like a union in SQL and is common when co…
- **Pivot & Transpose**
  - Pivoting turns unique values in one column into multiple new columns, reshaping data from a long format into a wide format, while transpose flips rows into columns and vice versa…
- **Parameters & Functions**
  - Parameters in Power Query are named values that can be reused across queries, such as a file path or a date range, making it easy to update many queries at once by changing a sing…
- **Query Folding**
  - Query folding is when Power Query translates its transformation steps back into a query that runs on the source system, such as SQL, instead of pulling all the raw data and transf…
- **Incremental Refresh**
  - Incremental refresh configures a dataset to only reload recent data on each refresh, rather than reprocessing the entire history every time. It uses date-based partitions defined…

### Function Families

- **Aggregation Functions**
  - Aggregation functions in DAX, such as SUM, AVERAGE, COUNT, and MIN, combine values across rows into a single number. They form the basis of most measures, often summing or averagi…
- **Logical Functions**
  - Logical functions in DAX, such as IF, AND, OR, and SWITCH, evaluate conditions and return different results depending on whether they are true or false. They are used to build con…
- **Window Functions**
  - Window functions in DAX, like OFFSET, INDEX, and WINDOW, let a calculation reference rows relative to the current one within an ordered set, such as the previous row or a moving r…
- **Iterator Functions**
  - Iterator functions in DAX, such as SUMX, AVERAGEX, and FILTER, loop through a table row by row, evaluating an expression for each row before combining the results. They are needed…
- **Table Manipulation**
  - Table manipulation functions in DAX, such as FILTER, ALL, VALUES, and SUMMARIZE, return or transform entire tables rather than single values, which are then used inside other func…

### Data Visualization

- **Drill-through & Drill-down**
  - Drill-through lets a user right-click a data point and jump to a separate detail page filtered to that specific selection, while drill-down lets a user click into a hierarchy with…

### Power BI Service

- **Buttons & Navigation**
  - Buttons in Power BI can trigger actions like navigating to another page, applying a bookmark, or opening a web URL, letting report builders create custom navigation beyond the def…
- **Cross-filtering**
  - Cross-filtering is the default behavior in Power BI where clicking on a data point in one visual filters the other visuals on the same page automatically. It happens because visua…

## Needs a human look

- only 88% of content items matched to graph nodes
- 15 archived items could not be placed

## Unplaced archived items

- Field Visibility (`2tXtiVyl0LiUDldc-dYOL`): no matching graph node
- Mobile App (`6Evp-E8U-n3EutKt2cqnX`): no matching graph node
- Power Query vs. Data Model (`8OG0BC-13asJ6Faxej27_`): no matching graph node
- Web & Open Data (`COxqpY6LmJI6S6saCFZEw`): no matching graph node
- How Data Flows (`Hk1qf_oY4SxVsjuoOd9nL`): no matching graph node
- Python in Power Query (`KPv8ilVsBsxnyLzhu3yxy`): no matching graph node
- Layout Frameworks (`UEO1KVLCqK4NbhnYa7mS6`): no matching graph node
- Data Categorization (`UfdiQrzMT5uQ7AGEa1gMH`): no matching graph node
- Role-Playing Dimensions (`_pT_-I07MtFVEN3uvkl2w`): no matching graph node
- Datasets & Dataflows (`hEx3FLGHzXOmGcZ-js24r`): no matching graph node
- Hierarchies (`teGp4rdsa8O-Au8mHbrkH`): no matching graph node
- Composite Keys (`v0_8BKYjUiEmQyb71ntr3`): no matching graph node
- Language Layer (`v6n_uRreDYk3NnwD4GLKN`): no matching graph node
- Model Organization (`vMqaPgnbF_ouOvBBgrRpk`): no matching graph node
- Naming Conventions (`xeJEDCBsv3XyfOC_SClR7`): no matching graph node
